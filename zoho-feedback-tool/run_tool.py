#!/usr/bin/env python3
"""
Quick runner script for the Zoho Feedback Tool
Provides a simple interface to run the tool with different options
"""

import asyncio
import argparse
import sys
from datetime import datetime
import json

from main import FeedbackProcessor
from utils.config import Config

def print_banner():
    """Print tool banner"""
    print("="*60)
    print("           ZOHO FEEDBACK PROCESSING TOOL")
    print("="*60)
    print(f"Started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print()

def print_config_summary(config: Config):
    """Print configuration summary"""
    summary = config.get_summary()
    print("Configuration Summary:")
    print("-" * 30)
    for key, value in summary.items():
        print(f"  {key.replace('_', ' ').title()}: {value}")
    print()

async def run_processing(args):
    """Run the feedback processing"""
    try:
        processor = FeedbackProcessor()
        
        if args.config_check:
            print("✅ Configuration check passed")
            return 0
        
        print("🚀 Starting feedback processing...")
        result = await processor.process_all_feedback()
        
        # Print results
        print("\n" + "="*50)
        print("           PROCESSING COMPLETE")
        print("="*50)
        print(f"📊 Total Records: {result.total_records}")
        print(f"🔄 Consolidated Issues: {result.consolidated_issues}")
        print(f"✅ Tasks Created: {result.tasks_created}")
        print(f"📧 Notifications Sent: {result.notifications_sent}")
        print(f"⏱️  Processing Time: {result.processing_time:.2f} seconds")
        print("="*50)
        
        if args.save_results:
            filename = f"results_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
            with open(filename, 'w') as f:
                json.dump(result.__dict__, f, indent=2)
            print(f"💾 Results saved to: {filename}")
        
        return 0
        
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        if args.verbose:
            import traceback
            traceback.print_exc()
        return 1

def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(
        description="Zoho Feedback Processing Tool",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python run_tool.py                    # Run normal processing
  python run_tool.py --config-check     # Check configuration only
  python run_tool.py --save-results     # Save results to JSON file
  python run_tool.py --verbose          # Show detailed output
        """
    )
    
    parser.add_argument(
        '--config-check', 
        action='store_true',
        help='Check configuration and exit'
    )
    
    parser.add_argument(
        '--save-results',
        action='store_true', 
        help='Save processing results to JSON file'
    )
    
    parser.add_argument(
        '--verbose', '-v',
        action='store_true',
        help='Show verbose output and stack traces'
    )
    
    parser.add_argument(
        '--no-banner',
        action='store_true',
        help='Skip banner display'
    )
    
    args = parser.parse_args()
    
    # Print banner unless disabled
    if not args.no_banner:
        print_banner()
    
    # Load and display config
    try:
        config = Config()
        if not args.no_banner:
            print_config_summary(config)
    except Exception as e:
        print(f"❌ Configuration Error: {str(e)}")
        return 1
    
    # Run processing
    exit_code = asyncio.run(run_processing(args))
    
    if not args.no_banner:
        print(f"\nCompleted at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    return exit_code

if __name__ == "__main__":
    sys.exit(main())