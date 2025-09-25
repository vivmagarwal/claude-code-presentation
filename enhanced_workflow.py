#!/usr/bin/env python3
"""
Enhanced Presentation Workflow with Browser Preview
Author: Claude Code
Purpose: Complete workflow with web preview before PPT generation
"""

import os
import sys
import subprocess
import webbrowser
from pathlib import Path
from presentation_generator import PresentationGenerator
from web_preview import run_preview_server
import threading
import time

class EnhancedPresentationWorkflow:
    def __init__(self):
        self.generator = PresentationGenerator()

    def run_interactive_workflow(self):
        """Main interactive workflow with browser preview"""
        print("🎯 Enhanced Presentation Generator")
        print("=" * 60)
        print("✨ Features:")
        print("  • AI-powered content analysis (GPT-5)")
        print("  • Browser-based slide preview & editing")
        print("  • Multiple export formats (PPT, PDF, HTML)")
        print("  • Real-time collaboration & feedback")
        print("  • High-quality AI image generation")
        print("=" * 60)

        # Check if all dependencies are installed
        if not self.check_dependencies():
            print("\n❌ Missing dependencies. Run setup first:")
            print("   python setup.py")
            return

        # Option 1: Command Line Workflow
        print("\n🔧 Choose your workflow:")
        print("1. 🌐 Browser Preview (Recommended)")
        print("2. 📝 Command Line Interface")
        print("3. 🚀 Quick Generate (Direct to PPT)")

        choice = input("\nSelect option (1-3): ").strip()

        if choice == "1":
            self.run_browser_workflow()
        elif choice == "2":
            self.run_cli_workflow()
        elif choice == "3":
            self.run_quick_workflow()
        else:
            print("Invalid choice. Starting browser workflow...")
            self.run_browser_workflow()

    def run_browser_workflow(self):
        """Launch browser-based workflow"""
        print("\n🌐 Starting browser-based presentation creator...")
        print("📋 Features available in browser:")
        print("  • Upload and analyze content")
        print("  • Preview all slides visually")
        print("  • Edit slides in real-time")
        print("  • Generate AI images")
        print("  • Get AI suggestions")
        print("  • Export when ready")

        print("\n🔄 Launching web server...")
        try:
            # Run the web preview server
            run_preview_server(port=5000, debug=False)
        except KeyboardInterrupt:
            print("\n👋 Presentation creator closed.")
        except Exception as e:
            print(f"\n❌ Server error: {e}")
            print("💡 Fallback to command line interface...")
            self.run_cli_workflow()

    def run_cli_workflow(self):
        """Traditional command line workflow"""
        print("\n📝 Command Line Interface")
        print("Enter your presentation content:")

        # Get content
        content = input("Paste your content: ")
        if not content.strip():
            print("❌ No content provided. Exiting...")
            return

        context = input("Context (audience, purpose, etc.): ")

        # Analyze content
        print("\n🔍 Analyzing content with AI...")
        analysis = self.generator.enhanced_content_analysis(content, context)

        print(f"\n📊 Analysis Results:")
        print(f"  Theme: {analysis.get('main_theme', 'Unknown')}")
        print(f"  Slides: {analysis.get('suggested_slide_count', 'Unknown')}")
        print(f"  Audience: {analysis.get('target_audience', 'Unknown')}")
        print(f"  Style: {analysis.get('visual_style_suggestion', 'Unknown')}")

        # Create plan
        print("\n📋 Creating slide plan...")
        plan = self.generator.create_slide_plan(content, analysis)

        # Show preview
        print(f"\n🎯 Presentation: '{plan.title}'")
        print(f"📝 Subtitle: {plan.subtitle}")
        print(f"👥 Audience: {plan.target_audience}")
        print(f"🎨 Style: {plan.design_style}")

        print(f"\n📄 Slides ({len(plan.slides)}):")
        for i, slide in enumerate(plan.slides[:5], 1):  # Show first 5
            print(f"  {i}. {slide.title}")
            if slide.bullet_points:
                for bullet in slide.bullet_points[:2]:
                    print(f"     • {bullet}")

        if len(plan.slides) > 5:
            print(f"  ... and {len(plan.slides) - 5} more slides")

        # Get feedback
        print("\n💭 Review Options:")
        print("1. Generate PPT now")
        print("2. Open in browser for editing")
        print("3. Make changes via command line")

        choice = input("Choose option (1-3): ").strip()

        if choice == "1":
            self.generate_final_ppt(plan)
        elif choice == "2":
            print("🌐 Switching to browser interface...")
            # Save current plan and open browser
            self.run_browser_workflow()
        else:
            print("💡 Command line editing not fully implemented.")
            print("🌐 Opening browser interface for editing...")
            self.run_browser_workflow()

    def run_quick_workflow(self):
        """Quick generation workflow"""
        print("\n🚀 Quick Generate Mode")
        content = input("Paste your content: ")
        if not content.strip():
            print("❌ No content provided.")
            return

        print("🔄 Processing content...")
        analysis = self.generator.enhanced_content_analysis(content, "")
        plan = self.generator.create_slide_plan(content, analysis)

        print(f"✅ Generated {len(plan.slides)} slides")
        self.generate_final_ppt(plan)

    def generate_final_ppt(self, plan):
        """Generate final PowerPoint presentation"""
        print("\n🎨 Generating PowerPoint presentation...")

        try:
            output_file = f"{plan.title.replace(' ', '_')}_presentation.pptx"
            final_path = self.generator.create_presentation(plan, output_file)

            print(f"✅ Presentation created: {final_path}")
            print(f"📊 Statistics:")
            print(f"  • {len(plan.slides)} slides")
            print(f"  • {plan.design_style} style")
            print(f"  • Target audience: {plan.target_audience}")

            # Ask to open file
            if input("\n📂 Open presentation? (y/n): ").lower().startswith('y'):
                self.open_file(final_path)

        except Exception as e:
            print(f"❌ Generation failed: {e}")

    def check_dependencies(self):
        """Check if all required dependencies are installed"""
        required_modules = [
            'flask',
            'python-pptx',
            'openai',
            'google.generativeai',
            'requests',
            'httpx'
        ]

        missing = []
        for module in required_modules:
            try:
                __import__(module.replace('-', '_'))
            except ImportError:
                missing.append(module)

        if missing:
            print(f"❌ Missing modules: {', '.join(missing)}")
            return False

        return True

    def open_file(self, filepath):
        """Open file with system default application"""
        try:
            if sys.platform.startswith('darwin'):  # macOS
                subprocess.run(['open', filepath])
            elif sys.platform.startswith('win'):   # Windows
                os.startfile(filepath)
            else:  # Linux
                subprocess.run(['xdg-open', filepath])
        except Exception as e:
            print(f"⚠️  Could not open file automatically: {e}")
            print(f"📁 File location: {os.path.abspath(filepath)}")

def main():
    """Main entry point"""
    workflow = EnhancedPresentationWorkflow()
    workflow.run_interactive_workflow()

if __name__ == "__main__":
    main()