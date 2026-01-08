#!/usr/bin/env python3
"""
AWS Compute Decision Tool - Interactive Referee
Helps users choose between EC2 and Lambda based on their specific requirements
"""

def get_user_input():
    """Collect user requirements through interactive questions"""
    print("🏆 AWS Compute Referee - EC2 vs Lambda Decision Tool")
    print("=" * 55)
    
    requirements = {}
    
    # Task duration
    print("\n📊 TASK CHARACTERISTICS")
    duration = input("Average task execution time (seconds, or 'unknown'): ").strip()
    if duration.lower() != 'unknown':
        try:
            requirements['duration'] = int(duration)
        except ValueError:
            requirements['duration'] = 'unknown'
    else:
        requirements['duration'] = 'unknown'
    
    # Traffic patterns
    print("\n🚦 TRAFFIC PATTERNS")
    print("1. Sporadic/unpredictable")
    print("2. Steady/consistent") 
    print("3. High bursts with quiet periods")
    print("4. Always-on/continuous")
    
    traffic = input("Select traffic pattern (1-4): ").strip()
    traffic_map = {
        '1': 'sporadic',
        '2': 'steady', 
        '3': 'bursty',
        '4': 'continuous'
    }
    requirements['traffic'] = traffic_map.get(traffic, 'unknown')
    
    # Usage frequency
    print("\n⏰ USAGE FREQUENCY")
    frequency = input("How often does your workload run? (hourly/daily/weekly/on-demand): ").strip().lower()
    requirements['frequency'] = frequency
    
    # Cost sensitivity
    print("\n💰 COST CONSIDERATIONS")
    print("1. Minimize total cost")
    print("2. Predictable monthly costs")
    print("3. Pay only for usage")
    print("4. Don't care about cost")
    
    cost_pref = input("Select cost preference (1-4): ").strip()
    cost_map = {
        '1': 'minimize',
        '2': 'predictable',
        '3': 'usage_based',
        '4': 'no_preference'
    }
    requirements['cost_preference'] = cost_map.get(cost_pref, 'minimize')
    
    # Control requirements
    print("\n🔧 CONTROL & CUSTOMIZATION")
    custom_os = input("Need custom OS or specific runtime? (y/n): ").strip().lower()
    requirements['custom_os'] = custom_os == 'y'
    
    persistent_state = input("Need persistent state/connections? (y/n): ").strip().lower()
    requirements['persistent_state'] = persistent_state == 'y'
    
    return requirements

def analyze_requirements(req):
    """Analyze requirements and provide recommendation"""
    lambda_score = 0
    ec2_score = 0
    reasons = []
    
    # Duration analysis
    if req['duration'] != 'unknown':
        if req['duration'] < 900:  # 15 minutes
            lambda_score += 3
            reasons.append("✅ Task duration < 15 minutes favors Lambda")
        else:
            ec2_score += 3
            reasons.append("✅ Task duration > 15 minutes favors EC2")
    
    # Traffic pattern analysis
    traffic = req['traffic']
    if traffic == 'sporadic':
        lambda_score += 3
        reasons.append("✅ Sporadic traffic pattern ideal for Lambda")
    elif traffic == 'steady' or traffic == 'continuous':
        ec2_score += 2
        reasons.append("✅ Steady/continuous traffic favors EC2")
    elif traffic == 'bursty':
        lambda_score += 2
        reasons.append("✅ Bursty traffic can benefit from Lambda auto-scaling")
    
    # Frequency analysis
    frequency = req['frequency']
    if frequency in ['on-demand', 'weekly']:
        lambda_score += 2
        reasons.append("✅ Infrequent usage favors Lambda (no idle costs)")
    elif frequency in ['hourly', 'daily']:
        if frequency == 'hourly':
            ec2_score += 1
            reasons.append("✅ Hourly usage may favor EC2 for cost efficiency")
    
    # Cost preference analysis
    cost_pref = req['cost_preference']
    if cost_pref == 'usage_based':
        lambda_score += 2
        reasons.append("✅ Pay-per-use preference aligns with Lambda")
    elif cost_pref == 'predictable':
        ec2_score += 2
        reasons.append("✅ Predictable costs favor EC2 Reserved Instances")
    
    # Control requirements
    if req['custom_os']:
        ec2_score += 3
        reasons.append("✅ Custom OS requirement necessitates EC2")
    
    if req['persistent_state']:
        ec2_score += 2
        reasons.append("✅ Persistent state requirement favors EC2")
    
    return lambda_score, ec2_score, reasons

def provide_recommendation(lambda_score, ec2_score, reasons):
    """Provide final recommendation with reasoning"""
    print("\n" + "=" * 55)
    print("🏆 REFEREE DECISION")
    print("=" * 55)
    
    print(f"\nLambda Score: {lambda_score}")
    print(f"EC2 Score: {ec2_score}")
    
    if lambda_score > ec2_score:
        winner = "AWS Lambda"
        confidence = "High" if lambda_score - ec2_score >= 3 else "Medium"
        print(f"\n🥇 WINNER: {winner} (Confidence: {confidence})")
    elif ec2_score > lambda_score:
        winner = "AWS EC2"
        confidence = "High" if ec2_score - lambda_score >= 3 else "Medium"
        print(f"\n🥇 WINNER: {winner} (Confidence: {confidence})")
    else:
        print(f"\n🤝 TIE: Consider hybrid approach or evaluate additional factors")
        winner = "Hybrid/Further Analysis"
    
    print("\n📋 REASONING:")
    for reason in reasons:
        print(f"  {reason}")
    
    return winner

def provide_next_steps(winner):
    """Provide actionable next steps based on recommendation"""
    print(f"\n🚀 NEXT STEPS:")
    
    if "Lambda" in winner:
        print("  1. Start with Lambda free tier (1M requests/month)")
        print("  2. Optimize memory allocation for your workload")
        print("  3. Monitor cold start times and consider provisioned concurrency")
        print("  4. Use AWS SAM or Serverless Framework for deployment")
        
    elif "EC2" in winner:
        print("  1. Choose appropriate instance type based on CPU/memory needs")
        print("  2. Consider Reserved Instances for predictable workloads")
        print("  3. Set up Auto Scaling for variable traffic")
        print("  4. Implement proper monitoring and cost optimization")
        
    else:  # Hybrid
        print("  1. Use Lambda for event-driven components")
        print("  2. Use EC2 for persistent services")
        print("  3. Consider containerized solutions (ECS/EKS)")
        print("  4. Prototype both approaches with small-scale tests")

def main():
    """Main execution flow"""
    try:
        requirements = get_user_input()
        lambda_score, ec2_score, reasons = analyze_requirements(requirements)
        winner = provide_recommendation(lambda_score, ec2_score, reasons)
        provide_next_steps(winner)
        
        print(f"\n📚 For detailed comparison, see: aws-compute-referee.md")
        print("=" * 55)
        
    except KeyboardInterrupt:
        print("\n\nDecision cancelled. Run again when ready!")
    except Exception as e:
        print(f"\nError: {e}")
        print("Please try again with valid inputs.")

if __name__ == "__main__":
    main()