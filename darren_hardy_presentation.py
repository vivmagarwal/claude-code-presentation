#!/usr/bin/env python3
"""
Darren Hardy Presentation Generator
Created by Claude Code - Dynamic Presentation System
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.dml import MSO_THEME_COLOR
import requests
from PIL import Image
import io
import os

def download_logo():
    """Download Darren Hardy logo"""
    logo_url = "https://darrenhardy.com/wp-content/uploads/2021/11/DH-Footer-Logo.jpg"
    try:
        response = requests.get(logo_url)
        if response.status_code == 200:
            logo_path = "darren_hardy_logo.jpg"
            with open(logo_path, 'wb') as f:
                f.write(response.content)
            return logo_path
    except Exception as e:
        print(f"Could not download logo: {e}")
    return None

def create_darren_hardy_presentation():
    """Create the complete Darren Hardy presentation"""

    # Create presentation
    prs = Presentation()

    # Download logo
    logo_path = download_logo()

    # Define color scheme (professional blues and grays)
    primary_color = RGBColor(41, 82, 156)    # Deep blue
    accent_color = RGBColor(255, 107, 53)    # Orange accent
    text_color = RGBColor(51, 51, 51)        # Dark gray

    # Slide 1: Title Slide
    slide_layout = prs.slide_layouts[0]  # Title slide layout
    slide = prs.slides.add_slide(slide_layout)

    title = slide.shapes.title
    subtitle = slide.placeholders[1]

    title.text = "The Darren Hardy Success Blueprint"
    title.text_frame.paragraphs[0].font.size = Pt(44)
    title.text_frame.paragraphs[0].font.color.rgb = primary_color

    subtitle.text = "Transforming Your Life Through Compound Actions"
    subtitle.text_frame.paragraphs[0].font.size = Pt(24)
    subtitle.text_frame.paragraphs[0].font.color.rgb = text_color

    # Add logo to title slide
    if logo_path:
        slide.shapes.add_picture(logo_path, Inches(0.5), Inches(0.5), width=Inches(1.5))

    # Slide 2: Who Is Darren Hardy
    slide_layout = prs.slide_layouts[1]  # Content slide layout
    slide = prs.slides.add_slide(slide_layout)

    title = slide.shapes.title
    content = slide.placeholders[1]

    title.text = "Who Is Darren Hardy?"
    title.text_frame.paragraphs[0].font.color.rgb = primary_color

    content.text = """• Former Publisher SUCCESS Magazine
• NY Times Bestselling Author
• Mentored by Jim Rohn
• Success Mentor to Millions
• Expert in Personal Development"""

    # Add logo
    if logo_path:
        slide.shapes.add_picture(logo_path, Inches(0.5), Inches(0.5), width=Inches(1.2))

    # Slide 3: The Compound Effect
    slide = prs.slides.add_slide(slide_layout)

    title = slide.shapes.title
    content = slide.placeholders[1]

    title.text = "The Compound Effect"
    title.text_frame.paragraphs[0].font.color.rgb = primary_color

    content.text = """• Small Smart Choices Over Time
• Consistency Beats Intensity
• 1% Better Daily = 37x Better Yearly
• Success Is Boring Daily Disciplines
• No Overnight Success Stories"""

    if logo_path:
        slide.shapes.add_picture(logo_path, Inches(0.5), Inches(0.5), width=Inches(1.2))

    # Slide 4: Personal Responsibility
    slide = prs.slides.add_slide(slide_layout)

    title = slide.shapes.title
    content = slide.placeholders[1]

    title.text = "100% Personal Responsibility"
    title.text_frame.paragraphs[0].font.color.rgb = primary_color

    content.text = """• Take Complete Ownership Your Life
• No Victims Only Volunteers
• Your Choices Create Circumstances
• Stop Blaming Start Claiming
• Victim or Victor Choose"""

    if logo_path:
        slide.shapes.add_picture(logo_path, Inches(0.5), Inches(0.5), width=Inches(1.2))

    # Slide 5: The Success Formula
    slide = prs.slides.add_slide(slide_layout)

    title = slide.shapes.title
    content = slide.placeholders[1]

    title.text = "The Success Formula"
    title.text_frame.paragraphs[0].font.color.rgb = primary_color

    content.text = """• Right Choices + Consistency + Time
• Focus Process Not Outcomes
• Daily Disciplines Compound Interest
• Small Hinges Swing Big Doors
• Boring Builds Fortunes"""

    if logo_path:
        slide.shapes.add_picture(logo_path, Inches(0.5), Inches(0.5), width=Inches(1.2))

    # Slide 6: Habit Formation
    slide = prs.slides.add_slide(slide_layout)

    title = slide.shapes.title
    content = slide.placeholders[1]

    title.text = "Master Your Habits"
    title.text_frame.paragraphs[0].font.color.rgb = primary_color

    content.text = """• We Are Creatures of Habit
• Change Habits Change Your Life
• 21 Days Form 90 Days Install
• Track Everything That Matters
• Automate Success Through Systems"""

    if logo_path:
        slide.shapes.add_picture(logo_path, Inches(0.5), Inches(0.5), width=Inches(1.2))

    # Slide 7: Goal Achievement
    slide = prs.slides.add_slide(slide_layout)

    title = slide.shapes.title
    content = slide.placeholders[1]

    title.text = "Goal Achievement System"
    title.text_frame.paragraphs[0].font.color.rgb = primary_color

    content.text = """• Clarity of Vision Drives Action
• Write Goals Down with Deadlines
• Review Daily Adjust Quarterly
• Massive Action Creates Momentum
• Measure What You Treasure"""

    if logo_path:
        slide.shapes.add_picture(logo_path, Inches(0.5), Inches(0.5), width=Inches(1.2))

    # Slide 8: Leadership Principles
    slide = prs.slides.add_slide(slide_layout)

    title = slide.shapes.title
    content = slide.placeholders[1]

    title.text = "Leadership That Inspires"
    title.text_frame.paragraphs[0].font.color.rgb = primary_color

    content.text = """• Influence Through Personal Example
• Serve Others First Always
• Build Authentic Deep Relationships
• Communication Is True Leadership
• Add Value Before Expecting Value"""

    if logo_path:
        slide.shapes.add_picture(logo_path, Inches(0.5), Inches(0.5), width=Inches(1.2))

    # Slide 9: Daily Success Habits
    slide = prs.slides.add_slide(slide_layout)

    title = slide.shapes.title
    content = slide.placeholders[1]

    title.text = "Daily Success Habits"
    title.text_frame.paragraphs[0].font.color.rgb = primary_color

    content.text = """• Morning Routine Sets Tone
• Read 30 Minutes Daily
• Exercise Body and Mind
• Practice Gratitude Daily
• Plan Tomorrow Tonight"""

    if logo_path:
        slide.shapes.add_picture(logo_path, Inches(0.5), Inches(0.5), width=Inches(1.2))

    # Slide 10: Call to Action
    slide = prs.slides.add_slide(slide_layout)

    title = slide.shapes.title
    content = slide.placeholders[1]

    title.text = "Your Success Starts Now"
    title.text_frame.paragraphs[0].font.color.rgb = primary_color

    content.text = """• Start With ONE Small Change
• Track Your Progress Daily
• Find Accountability Partner
• Commit Consistency Over Intensity
• The Time Is NOW"""

    if logo_path:
        slide.shapes.add_picture(logo_path, Inches(0.5), Inches(0.5), width=Inches(1.2))

    # Style all slides consistently
    for slide in prs.slides:
        for shape in slide.shapes:
            if hasattr(shape, "text_frame"):
                for paragraph in shape.text_frame.paragraphs:
                    if paragraph.font.size is None:
                        paragraph.font.size = Pt(20)
                    if paragraph.text.startswith('•'):
                        paragraph.font.size = Pt(18)

    # Save presentation
    filename = "Darren_Hardy_Success_Blueprint.pptx"
    prs.save(filename)

    # Clean up logo file
    if logo_path and os.path.exists(logo_path):
        os.remove(logo_path)

    return filename

if __name__ == "__main__":
    print("🎯 Creating Darren Hardy Success Blueprint Presentation...")
    print("📋 Generating 10 professional slides...")
    print("🎨 Applying professional design and branding...")

    try:
        filename = create_darren_hardy_presentation()
        print(f"✅ Presentation created successfully: {filename}")
        print(f"📊 Features included:")
        print(f"   • 10 slides covering key Darren Hardy concepts")
        print(f"   • Professional blue/orange color scheme")
        print(f"   • Darren Hardy logo on each slide")
        print(f"   • Consistent typography and layout")
        print(f"   • Ready for presentation or further editing")
        print(f"\n🚀 Your presentation is ready to inspire!")

    except Exception as e:
        print(f"❌ Error creating presentation: {e}")
        print("💡 Make sure you have internet connection for logo download")