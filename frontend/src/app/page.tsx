"use client";

import { useState, useEffect } from "react";
import { motion, AnimatePresence } from "framer-motion";
import { 
  Video, 
  Download, 
  Loader2, 
  CheckCircle, 
  AlertCircle,
  FileText,
  Zap,
  ArrowRight
} from "lucide-react";

type PipelineStep = "idle" | "downloading" | "processing" | "extracting" | "generating" | "delivering" | "success" | "error";

export default function Home() {
  const [url, setUrl] = useState("");
  const [userId, setUserId] = useState("807643342");
  const [status, setStatus] = useState<PipelineStep>("idle");
  const [jobId, setJobId] = useState<string | null>(null);
  const [message, setMessage] = useState("");

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!url) return;

    setStatus("downloading");
    setMessage("Initiating Reel Recall...");

    try {
      const response = await fetch("/api/v1/process-reel", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ url, user_id: userId }),
      });

      const data = await response.json();
      if (data.job_id) {
        setJobId(data.job_id);
      } else {
        throw new Error(data.error || "Failed to start extraction");
      }
    } catch (err: any) {
      setStatus("error");
      setMessage(err.message || "An error occurred");
    }
  };

  // Poll for status
  useEffect(() => {
    if (!jobId || status === "success" || status === "error") return;

    const interval = setInterval(async () => {
      try {
        const response = await fetch(`/api/v1/status/${jobId}`);
        const data = await response.json();

        if (data.status === "SUCCESS") {
          setStatus("success");
          setMessage("Reel delivered successfully to Telegram!");
          setJobId(null);
        } else if (data.status === "FAILURE") {
          setStatus("error");
          setMessage(data.error || "Extraction failed");
          setJobId(null);
        } else if (data.progress) {
          // If the backend had progress updates, we'd map them here
          // For now, we cycle through pseudo-steps based on time/state
          if (status === "downloading") setStatus("processing");
          else if (status === "processing") setStatus("extracting");
          else if (status === "extracting") setStatus("generating");
          else if (status === "generating") setStatus("delivering");
        }
      } catch (err) {
        console.error("Polling error:", err);
      }
    }, 3000);

    return () => clearInterval(interval);
  }, [jobId, status]);

  const steps = [
    { id: "downloading", label: "Downloading", icon: Download },
    { id: "processing", label: "Processing", icon: Zap },
    { id: "extracting", label: "AI Analysis", icon: Video },
    { id: "generating", label: "PDF Draft", icon: FileText },
    { id: "delivering", label: "Delivery", icon: CheckCircle },
  ];

  return (
    <main className="min-h-screen bg-[#0a0a0a] flex flex-col items-center justify-center p-6 text-white font-sans selection:bg-orange-500/30">
      {/* Background Glow */}
      <div className="fixed top-0 left-0 w-full h-full overflow-hidden pointer-events-none -z-10">
        <div className="absolute top-[-10%] left-[-10%] w-[40%] h-[40%] bg-orange-600/10 blur-[120px] rounded-full" />
        <div className="absolute bottom-[-10%] right-[-10%] w-[40%] h-[40%] bg-blue-600/10 blur-[120px] rounded-full" />
      </div>

      <motion.div 
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        className="w-full max-w-2xl space-y-8 text-center"
      >
        {/* Logo/Header */}
        <div className="space-y-2">
          <motion.div 
            whileHover={{ scale: 1.05 }}
            className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-orange-500/10 border border-orange-500/20 text-orange-500 text-sm font-medium mb-4"
          >
            <Zap className="w-4 h-4" />
            <span>AI-Powered Extraction</span>
          </motion.div>
          <h1 className="text-5xl font-bold tracking-tight">Reel<span className="text-orange-500">Recall</span></h1>
          <p className="text-white/50 text-lg">Turn Instagram Reels into structured PDF guides instantly.</p>
        </div>

        {/* Action Card */}
        <div className="glass p-8 rounded-3xl space-y-6">
          <form onSubmit={handleSubmit} className="space-y-4">
            <div className="flex flex-col space-y-2 text-left">
              <label className="text-sm font-medium text-white/40 ml-2">Instagram Reel URL</label>
              <div className="relative group">
                <input 
                  type="text" 
                  value={url}
                  onChange={(e) => setUrl(e.target.value)}
                  placeholder="https://www.instagram.com/reel/..."
                  className="input-field w-full group-hover:border-white/20 transition-colors"
                  disabled={status !== "idle" && status !== "success" && status !== "error"}
                />
                <button 
                  type="submit"
                  disabled={!url || (status !== "idle" && status !== "success" && status !== "error")}
                  className="absolute right-2 top-2 bottom-2 bg-orange-600 hover:bg-orange-500 disabled:bg-white/10 disabled:text-white/20 rounded-xl px-4 flex items-center gap-2 transition-all font-medium"
                >
                  {status === "idle" || status === "success" || status === "error" ? (
                    <>
                      <span>Recall</span>
                      <ArrowRight className="w-4 h-4" />
                    </>
                  ) : (
                    <Loader2 className="w-4 h-4 animate-spin" />
                  )}
                </button>
              </div>
            </div>
            
            <div className="flex items-center gap-2 px-2">
              <div className="h-[1px] flex-1 bg-white/5" />
              <span className="text-xs font-mono text-white/20 tracking-widest uppercase">Target Chat ID: {userId}</span>
              <div className="h-[1px] flex-1 bg-white/5" />
            </div>
          </form>

          {/* Pipeline Monitor */}
          <AnimatePresence>
            {status !== "idle" && (
              <motion.div 
                initial={{ opacity: 0, height: 0 }}
                animate={{ opacity: 1, height: "auto" }}
                exit={{ opacity: 0, height: 0 }}
                className="pt-6 border-t border-white/5 space-y-6"
              >
                {/* Visual Pipeline */}
                <div className="flex justify-between items-start relative px-2">
                  <div className="absolute top-4 left-0 right-0 h-[2px] bg-white/5 -z-10" />
                  
                  {steps.map((step, idx) => {
                    const Icon = step.icon;
                    const isActive = status === step.id;
                    const isCompleted = ["success", ...steps.slice(idx + 1).map(s => s.id)].includes(status) || status === "success";
                    
                    return (
                      <div key={step.id} className="flex flex-col items-center gap-2">
                        <div className={`
                          w-8 h-8 rounded-full flex items-center justify-center transition-all duration-500
                          ${isActive ? "bg-orange-500 shadow-lg shadow-orange-500/20 scale-125" : ""}
                          ${isCompleted ? "bg-secondary text-white" : "bg-white/5 text-white/20"}
                        `}>
                          {isCompleted ? <CheckCircle className="w-5 h-5" /> : <Icon className="w-4 h-4" />}
                        </div>
                        <span className={`text-[10px] font-medium uppercase tracking-tighter ${isActive ? "text-orange-500" : "text-white/20"}`}>
                          {step.label}
                        </span>
                      </div>
                    );
                  })}
                </div>

                {/* Status Text */}
                <div className={`
                  flex items-center justify-center gap-2 text-sm font-medium p-3 rounded-2xl
                  ${status === "success" ? "bg-green-500/10 text-green-400 border border-green-500/10" : ""}
                  ${status === "error" ? "bg-red-500/10 text-red-400 border border-red-500/10" : ""}
                  ${!["success", "error"].includes(status) ? "text-white/40" : ""}
                `}>
                  {status === "success" && <CheckCircle className="w-4 h-4" />}
                  {status === "error" && <AlertCircle className="w-4 h-4" />}
                  {!["success", "error"].includes(status) && <Loader2 className="w-4 h-4 animate-spin" />}
                  <span>{message}</span>
                </div>
              </motion.div>
            )}
          </AnimatePresence>
        </div>

        {/* Footer Info */}
        <p className="text-white/20 text-xs font-mono">
          Powered by Gemini 2.0 Flash & FPDF2 Engine
        </p>
      </motion.div>
    </main>
  );
}
