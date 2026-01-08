# AWS Compute Referee: EC2 vs Lambda Decision Tool

## Quick Decision Matrix

### Task Duration Rules

**Choose Lambda when:**
- Tasks complete in < 15 minutes
- Event-driven workloads (API calls, file uploads, triggers)
- Intermittent or unpredictable execution patterns
- Functions that can be stateless

**Choose EC2 when:**
- Tasks run > 15 minutes consistently
- Long-running services (web servers, databases, background workers)
- Applications requiring persistent state
- Custom runtime environments or specific OS requirements

### Traffic Pattern Rules

**Choose Lambda for:**
- **Sporadic Traffic**: Perfect for unpredictable bursts
- **Zero to Hero Scaling**: Automatic scaling from 0 to 1000+ concurrent executions
- **Event-Driven Spikes**: File uploads, webhook processing, scheduled tasks
- **Variable Load**: Traffic that varies dramatically throughout the day

**Choose EC2 for:**
- **Steady Traffic**: Consistent baseline load with predictable patterns
- **High-Volume Sustained**: Applications serving continuous requests
- **Gradual Scaling**: When you can predict and plan capacity needs
- **Always-On Services**: Applications that need to maintain connections or state

### Cost Sensitivity Rules

**Lambda is cheaper when:**
- Total execution time < 400,000 GB-seconds/month (free tier)
- Sporadic usage patterns
- You can optimize memory allocation (128MB-10GB range)
- No idle time costs matter to you

**EC2 is cheaper when:**
- Consistent usage > 30% of the time
- You can commit to Reserved Instances (up to 75% savings)
- Using Spot Instances for fault-tolerant workloads (up to 90% savings)
- High memory/CPU requirements that would be expensive in Lambda

## Detailed Decision Framework

### Cost Analysis

#### Lambda Pricing Structure
- **Invocation Cost**: $0.20 per 1M requests (first 1M free)
- **Duration Cost**: $0.00001667 per GB-second
- **No idle costs**: Pay only for actual execution time
- **Free Tier**: 1M requests + 400,000 GB-seconds monthly

#### EC2 Pricing Structure
- **On-Demand**: $0.004-$40+ per hour depending on instance type
- **Reserved Instances**: 30-75% savings with 1-3 year commitments
- **Spot Instances**: Up to 90% savings for interruptible workloads
- **Always running costs**: Pay for allocated time, not just usage

### Control & Flexibility Comparison

#### Lambda Limitations
- 15-minute maximum execution time
- 10GB memory limit
- Limited runtime environments
- No persistent local storage
- Cold start latency (100ms-10s)
- Stateless execution model

#### EC2 Advantages
- Full OS control and customization
- Unlimited execution time
- Any software stack or runtime
- Persistent storage options
- Network configuration control
- Custom security configurations

## Decision Tree

```
Start Here: What type of workload do you have?

├── Event-driven/Triggered Tasks
│   ├── < 15 minutes execution → Lambda
│   └── > 15 minutes execution → EC2
│
├── Always-on Services
│   ├── Predictable load → EC2 (Reserved Instances)
│   └── Highly variable load → Consider containerized solutions
│
├── Batch Processing
│   ├── < 15 minutes per job → Lambda
│   ├── > 15 minutes per job → EC2 (Spot Instances)
│   └── Mixed duration → Hybrid approach
│
└── Web Applications
    ├── API endpoints with quick responses → Lambda
    ├── Traditional web servers → EC2
    └── Microservices → Consider both based on service characteristics
```

## Real-World Scenarios

### Lambda Wins
- **Image Processing**: Resize images on S3 upload
- **API Backends**: REST APIs with quick database queries
- **Data Transformation**: ETL jobs processing small to medium datasets
- **Scheduled Tasks**: Daily reports, cleanup jobs, monitoring
- **Webhooks**: Processing third-party service notifications

### EC2 Wins
- **Web Servers**: Traditional LAMP/MEAN stack applications
- **Databases**: Self-managed database instances
- **Machine Learning**: Training models or inference servers
- **Game Servers**: Real-time multiplayer games
- **Legacy Applications**: Existing apps requiring specific environments

### Hybrid Approaches
- **Frontend**: Static site on S3/CloudFront
- **API Layer**: Lambda for lightweight endpoints
- **Heavy Processing**: EC2 for complex computations
- **Database**: RDS or EC2-hosted databases
- **File Processing**: Lambda triggers with EC2 workers for large files

## Cost Optimization Tips

### Lambda Optimization
- Right-size memory allocation (affects CPU and cost)
- Minimize cold starts with provisioned concurrency
- Use ARM-based Graviton2 processors (20% cost savings)
- Optimize code for faster execution

### EC2 Optimization
- Use Reserved Instances for predictable workloads
- Leverage Spot Instances for fault-tolerant applications
- Right-size instances based on actual usage
- Use Auto Scaling to match capacity with demand
- Consider Savings Plans for flexible commitments

## Migration Considerations

### Lambda to EC2
- When hitting Lambda limits (time, memory, concurrency)
- Need for persistent connections or state
- Require specific OS or runtime configurations
- Cost becomes prohibitive due to high usage

### EC2 to Lambda
- Reduce operational overhead
- Improve cost efficiency for sporadic workloads
- Simplify scaling and availability
- Focus on code rather than infrastructure management