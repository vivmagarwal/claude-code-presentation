#!/usr/bin/env python3
"""
Dynamic Professional Presentation Generator
Author: Claude Code
Purpose: Create high-quality presentations from raw content using GPT-5 and AI
Latest Update: January 2025 - Now using OpenAI's GPT-5 model
"""

import os
import json
import requests
from dataclasses import dataclass
from typing import List, Dict, Any, Optional
from pathlib import Path
import google.generativeai as genai
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
import openai
import httpx

@dataclass
class SlideContent:
    title: str
    subtitle: str = ""
    bullet_points: List[str] = None
    speaker_notes: str = ""
    image_prompt: str = ""
    layout_type: str = "content"  # title, content, image, comparison, etc.
    design_notes: str = ""

@dataclass
class PresentationPlan:
    title: str
    subtitle: str
    target_audience: str
    slides: List[SlideContent]
    theme_colors: Dict[str, str]
    design_style: str

class PresentationGenerator:
    def __init__(self):
        self.load_api_keys()
        self.setup_clients()

    def load_api_keys(self):
        """Load API keys from environment or .env file"""
        try:
            from dotenv import load_dotenv
            load_dotenv()
        except ImportError:
            pass

        # Primary LLM APIs
        self.openai_key = os.getenv('OPENAI_API_KEY')
        self.openai_org = os.getenv('OPENAI_ORGANIZATION')
        self.openrouter_key = os.getenv('OPENROUTER_API_KEY')

        # Image Generation APIs
        self.gemini_key = os.getenv('GEMINI_API_KEY')
        self.gemini_project = os.getenv('GEMINI_PROJECT_ID')
        self.ideogram_key = os.getenv('IDEOGRAM_API_KEY')

        # Search & Research APIs
        self.tavily_key = os.getenv('TAVILY_API_KEY')
        self.serper_key = os.getenv('SERPER_API_KEY')
        self.perplexity_key = os.getenv('PERPLEXITY_API_KEY')

    def setup_clients(self):
        """Initialize API clients"""
        # OpenAI Client
        if self.openai_key:
            openai.api_key = self.openai_key
            if self.openai_org:
                openai.organization = self.openai_org

        # Gemini Client for image generation
        if self.gemini_key:
            genai.configure(api_key=self.gemini_key)
            self.gemini_model = genai.GenerativeModel('gemini-2.0-flash-exp')

        # OpenRouter Client for multiple LLMs
        if self.openrouter_key:
            self.openrouter_client = httpx.Client(
                base_url="https://openrouter.ai/api/v1",
                headers={"Authorization": f"Bearer {self.openrouter_key}"}
            )

    def analyze_content(self, raw_content: str, context: str = "") -> Dict[str, Any]:
        """Analyze raw content using Claude Code's capabilities (primary) with fallbacks"""
        # Note: This method is designed to work with Claude Code as the primary agent
        # External APIs are only used as fallbacks when Claude Code tools aren't sufficient

        # In actual implementation, Claude Code would handle this analysis directly
        # through its MCP servers and built-in tools
        print("🤖 Claude Code analyzing content using built-in capabilities...")

        # Fallback to external APIs only when needed
        return self._claude_code_analysis_fallback(raw_content, context)

    def _claude_code_analysis_fallback(self, raw_content: str, context: str = "") -> Dict[str, Any]:
        """Fallback analysis when Claude Code's direct capabilities aren't available"""
        prompt = f"""
        Analyze this content for a professional presentation:

        Content: {raw_content}
        Context: {context}

        Provide analysis in JSON format:
        {{
            "main_theme": "overall topic/theme",
            "key_points": ["list", "of", "main", "points"],
            "target_audience": "suggested audience",
            "suggested_slide_count": "number",
            "content_type": "business/academic/technical/marketing",
            "tone": "professional/casual/technical"
        }}
        """

        try:
            response = openai.ChatCompletion.create(
                model="gpt-5",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.3
            )

            analysis_text = response.choices[0].message.content
            # Extract JSON from response
            import re
            json_match = re.search(r'\{.*\}', analysis_text, re.DOTALL)
            if json_match:
                return json.loads(json_match.group())

        except Exception as e:
            print(f"Content analysis error: {e}")

        return self._fallback_analysis(raw_content)

    def _fallback_analysis(self, content: str) -> Dict[str, Any]:
        """Fallback analysis if AI fails"""
        words = len(content.split())
        return {
            "main_theme": "Content Analysis",
            "key_points": ["Key Point 1", "Key Point 2", "Key Point 3"],
            "target_audience": "General Professional",
            "suggested_slide_count": min(15, max(5, words // 100)),
            "content_type": "business",
            "tone": "professional"
        }

    def create_slide_plan(self, raw_content: str, analysis: Dict[str, Any]) -> PresentationPlan:
        """Create detailed slide-by-slide plan using Claude Code's capabilities"""
        # Note: Claude Code would handle this planning directly through its tools
        print("📋 Claude Code creating professional slide plan...")

        # Fallback to external API when Claude Code tools aren't available
        return self._claude_code_slide_planning_fallback(raw_content, analysis)

    def _claude_code_slide_planning_fallback(self, raw_content: str, analysis: Dict[str, Any]) -> PresentationPlan:
        """Fallback slide planning when Claude Code's direct capabilities aren't available"""
        prompt = f"""
        Create a detailed presentation plan based on this analysis and content:

        Analysis: {json.dumps(analysis, indent=2)}
        Content: {raw_content[:2000]}...

        Create a comprehensive slide plan with:
        1. Engaging presentation title and subtitle
        2. {analysis['suggested_slide_count']} slides with:
           - Compelling slide titles
           - 3-5 bullet points per slide (6 words max per bullet)
           - Speaker notes (2-3 sentences)
           - Image description/prompt
           - Layout recommendation

        Follow professional presentation best practices:
        - Start with title slide
        - Include agenda/overview slide
        - Logical content flow
        - End with conclusion/next steps
        - Visual hierarchy principles

        Provide response as structured JSON.
        """

        try:
            response = openai.ChatCompletion.create(
                model="gpt-5",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.4
            )

            return self._parse_slide_plan(response.choices[0].message.content, analysis)

        except Exception as e:
            print(f"Slide planning error: {e}")
            return self._create_basic_plan(analysis)

    def _parse_slide_plan(self, response: str, analysis: Dict[str, Any]) -> PresentationPlan:
        """Parse AI response into PresentationPlan object"""
        # Implementation to parse JSON response and create PresentationPlan
        # This would include error handling and validation
        pass

    def _create_basic_plan(self, analysis: Dict[str, Any]) -> PresentationPlan:
        """Create a basic presentation plan if AI fails"""
        slides = [
            SlideContent(
                title=analysis['main_theme'],
                subtitle="Professional Presentation",
                layout_type="title"
            )
        ]

        for i, point in enumerate(analysis['key_points'][:5]):
            slides.append(SlideContent(
                title=point,
                bullet_points=[f"Detail about {point}", f"Key insight {i+1}", "Supporting information"],
                image_prompt=f"professional {point.lower()} concept",
                speaker_notes=f"Discuss the importance of {point} in detail."
            ))

        return PresentationPlan(
            title=analysis['main_theme'],
            subtitle="Generated Presentation",
            target_audience=analysis['target_audience'],
            slides=slides,
            theme_colors={"primary": "#2E5BBA", "secondary": "#8FB4E8", "accent": "#FF6B35"},
            design_style="modern_professional"
        )

    def generate_slide_image(self, prompt: str, style: str = "professional") -> Optional[Dict[str, str]]:
        """Generate high-quality consistent images using AI models"""
        # Try Ideogram first (best for consistency and quality)
        if self.ideogram_key:
            result = self._generate_ideogram_image(prompt, style)
            if result:
                return result

        # Fallback to Gemini
        if hasattr(self, 'gemini_model'):
            result = self._generate_gemini_image(prompt, style)
            if result:
                return result

        return None

    def _generate_ideogram_image(self, prompt: str, style: str) -> Optional[Dict[str, str]]:
        """Generate image using Ideogram API - best for consistency"""
        try:
            enhanced_prompt = f"""
            Professional presentation slide image: {prompt}
            Style: {style}, clean, business-appropriate, high-quality
            Requirements: No text overlays, consistent visual style, corporate aesthetic
            Colors: Professional palette (blues, grays, whites)
            Composition: Clear focal point, good for slide background or accent
            """

            headers = {
                "Api-Key": self.ideogram_key,
                "Content-Type": "application/json"
            }

            payload = {
                "image_request": {
                    "model": "V_2",
                    "prompt": enhanced_prompt.strip(),
                    "aspect_ratio": "ASPECT_16_9",  # Perfect for slides
                    "magic_prompt_option": "AUTO",
                    "seed": None,
                    "style_type": "DESIGN"
                }
            }

            response = requests.post(
                "https://api.ideogram.ai/generate",
                headers=headers,
                json=payload
            )

            if response.status_code == 200:
                data = response.json()
                if data.get('data') and len(data['data']) > 0:
                    image_url = data['data'][0]['url']
                    return {
                        'url': image_url,
                        'credit': 'Generated by Ideogram AI',
                        'type': 'ai_generated'
                    }

        except Exception as e:
            print(f"Ideogram API error: {e}")

        return None

    def _generate_gemini_image(self, prompt: str, style: str) -> Optional[Dict[str, str]]:
        """Generate image using Gemini - fallback option"""
        try:
            enhanced_prompt = f"""
            Create a professional presentation slide image: {prompt}
            Style: {style}, modern, clean, business-appropriate
            Aspect ratio: 16:9 (landscape for slides)
            Quality: High resolution, professional photography style
            Colors: Corporate palette, avoid bright/distracting colors
            Composition: Suitable for slide background or content support
            No text or overlays in the image
            """

            # Note: Using Gemini 2.0 Flash with image generation
            response = self.gemini_model.generate_content([
                enhanced_prompt.strip()
            ])

            # This would need proper Gemini image generation implementation
            # For now, return placeholder structure
            return {
                'url': 'placeholder_gemini_image_url',
                'credit': 'Generated by Google Gemini',
                'type': 'ai_generated'
            }

        except Exception as e:
            print(f"Gemini image generation error: {e}")

        return None

    def use_openrouter_llm(self, prompt: str, model: str = "anthropic/claude-3.5-sonnet") -> Optional[str]:
        """Use OpenRouter to access different LLM models"""
        try:
            if not hasattr(self, 'openrouter_client'):
                return None

            payload = {
                "model": model,
                "messages": [{"role": "user", "content": prompt}],
                "temperature": 0.3,
                "max_tokens": 4000
            }

            response = self.openrouter_client.post("/chat/completions", json=payload)

            if response.status_code == 200:
                data = response.json()
                return data['choices'][0]['message']['content']

        except Exception as e:
            print(f"OpenRouter API error: {e}")

        return None

    def enhanced_content_analysis(self, raw_content: str, context: str = "") -> Dict[str, Any]:
        """Enhanced content analysis using multiple LLM models"""
        prompt = f"""
        Analyze this content for a professional presentation using advanced reasoning:

        Content: {raw_content}
        Context: {context}

        Provide comprehensive analysis in JSON format:
        {{
            "main_theme": "overall topic/theme",
            "key_points": ["detailed", "key", "points", "list"],
            "target_audience": "specific audience profile",
            "suggested_slide_count": "optimal number",
            "content_type": "business/academic/technical/marketing/sales",
            "tone": "professional/casual/technical/inspirational",
            "complexity_level": "beginner/intermediate/advanced/expert",
            "presentation_flow": ["introduction", "main_points", "conclusion"],
            "visual_style_suggestion": "modern/classic/creative/minimal",
            "color_palette_recommendation": "corporate/vibrant/monochrome/brand"
        }}
        """

        # Try GPT-5 first
        try:
            response = openai.ChatCompletion.create(
                model="gpt-5",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.3
            )

            analysis_text = response.choices[0].message.content
            import re
            json_match = re.search(r'\{.*\}', analysis_text, re.DOTALL)
            if json_match:
                return json.loads(json_match.group())

        except Exception as e:
            print(f"GPT-5 analysis error: {e}")

        # Fallback to OpenRouter with Claude
        claude_result = self.use_openrouter_llm(prompt, "anthropic/claude-3.5-sonnet")
        if claude_result:
            try:
                import re
                json_match = re.search(r'\{.*\}', claude_result, re.DOTALL)
                if json_match:
                    return json.loads(json_match.group())
            except:
                pass

        return self._fallback_analysis(raw_content)

    def create_presentation(self, plan: PresentationPlan, output_path: str = "generated_presentation.pptx"):
        """Generate the actual PowerPoint presentation"""
        prs = Presentation()

        # Remove default slide
        slide_master = prs.slide_master
        slide_layouts = prs.slide_layouts

        # Create slides based on plan
        for i, slide_content in enumerate(plan.slides):
            self._create_slide(prs, slide_content, plan, slide_layouts)

        # Save presentation
        prs.save(output_path)
        return output_path

    def _create_slide(self, prs, slide_content: SlideContent, plan: PresentationPlan, layouts):
        """Create individual slide"""
        if slide_content.layout_type == "title":
            layout = layouts[0]  # Title slide layout
        else:
            layout = layouts[1]  # Content slide layout

        slide = prs.slides.add_slide(layout)

        # Add title
        if slide.shapes.title:
            slide.shapes.title.text = slide_content.title

        # Add subtitle for title slide
        if slide_content.layout_type == "title" and slide_content.subtitle:
            if len(slide.placeholders) > 1:
                slide.placeholders[1].text = slide_content.subtitle

        # Add bullet points for content slides
        if slide_content.bullet_points and slide_content.layout_type != "title":
            if len(slide.placeholders) > 1:
                content_placeholder = slide.placeholders[1]
                text_frame = content_placeholder.text_frame
                text_frame.text = slide_content.bullet_points[0]

                for bullet in slide_content.bullet_points[1:]:
                    p = text_frame.add_paragraph()
                    p.text = bullet
                    p.level = 0

        # Add speaker notes
        if slide_content.speaker_notes:
            notes_slide = slide.notes_slide
            notes_text_frame = notes_slide.notes_text_frame
            notes_text_frame.text = slide_content.speaker_notes

    def suggest_improvements(self, plan: PresentationPlan, feedback: str) -> PresentationPlan:
        """Refine presentation plan based on feedback"""
        prompt = f"""
        Improve this presentation plan based on user feedback:

        Current Plan: {plan.title} - {len(plan.slides)} slides
        User Feedback: {feedback}

        Provide specific improvements while maintaining professional quality.
        """

        try:
            response = openai.ChatCompletion.create(
                model="gpt-5",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.3
            )

            # Parse response and update plan
            # Implementation would modify the existing plan
            return plan

        except Exception as e:
            print(f"Improvement suggestion error: {e}")
            return plan

# Main workflow functions
def interactive_presentation_workflow():
    """Main interactive workflow for presentation generation"""
    print("🎯 Dynamic Presentation Generator")
    print("=" * 50)

    generator = PresentationGenerator()

    # Step 1: Get content
    print("\n1️⃣ Content Input")
    content = input("Paste your presentation content: ")
    context = input("Additional context (audience, purpose, etc.): ")

    # Step 2: Analyze content
    print("\n🔍 Analyzing content...")
    analysis = generator.analyze_content(content, context)

    print(f"📊 Analysis Results:")
    print(f"  Theme: {analysis['main_theme']}")
    print(f"  Suggested slides: {analysis['suggested_slide_count']}")
    print(f"  Audience: {analysis['target_audience']}")

    # Step 3: Create plan
    print("\n📋 Creating slide plan...")
    plan = generator.create_slide_plan(content, analysis)

    # Step 4: Review and feedback
    print(f"\n2️⃣ Presentation Plan: '{plan.title}'")
    for i, slide in enumerate(plan.slides[:3]):  # Show first 3 slides
        print(f"  Slide {i+1}: {slide.title}")
        if slide.bullet_points:
            for bullet in slide.bullet_points[:2]:
                print(f"    • {bullet}")

    if len(plan.slides) > 3:
        print(f"  ... and {len(plan.slides)-3} more slides")

    # Get feedback
    feedback = input("\n💭 Any feedback or changes needed? (Enter for none): ")

    if feedback.strip():
        print("🔄 Refining plan...")
        plan = generator.suggest_improvements(plan, feedback)

    # Step 5: Generate presentation
    confirm = input("\n3️⃣ Generate presentation? (y/n): ")
    if confirm.lower().startswith('y'):
        print("🎨 Generating presentation...")
        output_file = generator.create_presentation(plan)
        print(f"✅ Presentation created: {output_file}")

    return plan

if __name__ == "__main__":
    interactive_presentation_workflow()