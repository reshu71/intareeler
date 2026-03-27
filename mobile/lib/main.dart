import 'package:flutter/material.dart';
import 'dart:async';
import 'package:receive_sharing_intent/receive_sharing_intent.dart';
import 'package:http/http.dart' as http;
import 'dart:convert';
import 'package:flutter_spinkit/flutter_spinkit.dart';
import 'package:google_fonts/google_fonts.dart';

void main() => runApp(const ReelRecallApp());

class ReelRecallApp extends StatelessWidget {
  const ReelRecallApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      debugShowCheckedModeBanner: false,
      theme: ThemeData(
        brightness: Brightness.dark,
        primaryColor: Colors.orange,
        textTheme: GoogleFonts.interTextTheme(ThemeData.dark().textTheme),
      ),
      home: const ShareHandlerScreen(),
    );
  }
}

class ShareHandlerScreen extends StatefulWidget {
  const ShareHandlerScreen({super.key});

  @override
  State<ShareHandlerScreen> createState() => _ShareHandlerScreenState();
}

class _ShareHandlerScreenState extends State<ShareHandlerScreen> {
  late StreamSubscription _intentDataStreamSubscription;
  String? _sharedText;
  bool _isProcessing = false;
  String _statusMessage = "Waiting for Reel...";

  @override
  void initState() {
    super.initState();
    // For sharing or opening urls/text coming from outside the app while the app is in the memory
    _intentDataStreamSubscription =
        ReceiveSharingIntent.getTextStream().listen((String value) {
      _processUrl(value);
    }, onError: (err) {
      print("getLinkStream error: $err");
    });

    // For sharing or opening urls/text coming from outside the app while the app is closed
    ReceiveSharingIntent.getInitialText().then((String? value) {
      if (value != null) {
        _processUrl(value);
      }
    });
  }

  @override
  void dispose() {
    _intentDataStreamSubscription.cancel();
    super.dispose();
  }

  Future<void> _processUrl(String url) async {
    // Regex to filter Instagram Reel URLs
    if (url.contains("instagram.com/reels/") || url.contains("instagram.com/reel/")) {
      setState(() {
        _sharedText = url;
        _isProcessing = true;
        _statusMessage = "Sending to ReelRecall Backend...";
      });

      try {
        // REPLACE with your actual Railway/Local Tunnel URL
        const String apiUrl = "http://localhost:8000/api/v1/process-reel";
        
        final response = await http.post(
          Uri.parse(apiUrl),
          headers: {"Content-Type": "application/json"},
          body: jsonEncode({
            "url": url,
            "user_id": "demo_user_123"
          }),
        );

        if (response.statusCode == 200) {
          final data = jsonDecode(response.body);
          setState(() {
            _statusMessage = "Job Queued: ${data['job_id']}\nCheck Telegram soon!";
          });
        } else {
          setState(() {
            _statusMessage = "Error: ${response.reasonPhrase}";
          });
        }
      } catch (e) {
        setState(() {
          _statusMessage = "Connection Failed: $e";
        });
      } finally {
        setState(() {
          _isProcessing = false;
        });
      }
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: Colors.black,
      body: Center(
        child: Padding(
          padding: const EdgeInsets.all(24.0),
          child: Column(
            mainAxisAlignment: MainAxisAlignment.center,
            children: [
              const Icon(Icons.movie_filter, color: Colors.orange, size: 80),
              const SizedBox(height: 24),
              Text(
                "ReelRecall",
                style: GoogleFonts.outfit(
                  fontSize: 32,
                  fontWeight: FontWeight.bold,
                  color: Colors.white,
                ),
              ),
              const SizedBox(height: 8),
              Text(
                "Ephemeral to Essential",
                style: GoogleFonts.inter(
                  fontSize: 14,
                  color: Colors.white54,
                  letterSpacing: 2,
                ),
              ),
              const SizedBox(height: 60),
              if (_isProcessing)
                const SpinKitDoubleBounce(color: Colors.orange, size: 50.0)
              else
                Text(
                  _statusMessage,
                  textAlign: TextAlign.center,
                  style: const TextStyle(color: Colors.white70, fontSize: 16),
                ),
              const SizedBox(height: 40),
              if (_sharedText != null)
                Container(
                  padding: const EdgeInsets.all(12),
                  decoration: BoxDecoration(
                    color: Colors.white10,
                    borderRadius: BorderRadius.circular(8),
                  ),
                  child: Text(
                    _sharedText!,
                    style: const TextStyle(color: Colors.white38, fontSize: 12),
                  ),
                ),
            ],
          ),
        ),
      ),
    );
  }
}
