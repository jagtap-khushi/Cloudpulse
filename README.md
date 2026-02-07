# CloudPulse
Real-time event-driven cloud identity management.

## Architecture
┌─────────────┐     ┌──────────────┐     ┌─────────────┐
│   Kafka     │────▶│  CloudPulse  │────▶│  GCP/AWS    │
│   Events    │     │     API      │     │   IAM       │
└─────────────┘     └──────────────┘     └─────────────┘
│
┌──────┴──────┐
│  ML Anomaly │
│  Detection  │
└─────────────┘
