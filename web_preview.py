#!/usr/bin/env python3
"""
Web-based Presentation Preview System
Author: Claude Code
Purpose: Interactive browser preview for presentations before PPT export
"""

from flask import Flask, render_template, jsonify, request, send_file
import json
import os
from dataclasses import asdict
from presentation_generator import PresentationGenerator, PresentationPlan, SlideContent
import webbrowser
from threading import Timer
import tempfile

app = Flask(__name__)
app.secret_key = 'presentation_preview_secret_key'

# Global variables for session management
current_plan = None
generator = None

def initialize_generator():
    """Initialize the presentation generator"""
    global generator
    if generator is None:
        generator = PresentationGenerator()

@app.route('/')
def index():
    """Main preview interface"""
    return render_template('preview.html')

@app.route('/api/upload_content', methods=['POST'])
def upload_content():
    """Receive and analyze content from user"""
    global current_plan, generator

    try:
        data = request.get_json()
        raw_content = data.get('content', '')
        context = data.get('context', '')

        initialize_generator()

        # Analyze content
        analysis = generator.enhanced_content_analysis(raw_content, context)

        # Create initial presentation plan
        current_plan = generator.create_slide_plan(raw_content, analysis)

        return jsonify({
            'success': True,
            'analysis': analysis,
            'slide_count': len(current_plan.slides),
            'title': current_plan.title,
            'subtitle': current_plan.subtitle
        })

    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/get_slides')
def get_slides():
    """Get current slide plan for preview"""
    global current_plan

    if current_plan is None:
        return jsonify({'success': False, 'error': 'No presentation plan available'})

    try:
        # Convert slides to dict format for JSON serialization
        slides_data = []
        for i, slide in enumerate(current_plan.slides):
            slide_dict = asdict(slide)
            slide_dict['slide_number'] = i + 1
            slides_data.append(slide_dict)

        return jsonify({
            'success': True,
            'presentation': {
                'title': current_plan.title,
                'subtitle': current_plan.subtitle,
                'target_audience': current_plan.target_audience,
                'theme_colors': current_plan.theme_colors,
                'design_style': current_plan.design_style,
                'slides': slides_data
            }
        })

    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/update_slide', methods=['POST'])
def update_slide():
    """Update specific slide content"""
    global current_plan

    try:
        data = request.get_json()
        slide_index = data.get('slide_index')
        updates = data.get('updates')

        if current_plan is None or slide_index >= len(current_plan.slides):
            return jsonify({'success': False, 'error': 'Invalid slide index'})

        slide = current_plan.slides[slide_index]

        # Update slide properties
        if 'title' in updates:
            slide.title = updates['title']
        if 'subtitle' in updates:
            slide.subtitle = updates['subtitle']
        if 'bullet_points' in updates:
            slide.bullet_points = updates['bullet_points']
        if 'speaker_notes' in updates:
            slide.speaker_notes = updates['speaker_notes']
        if 'image_prompt' in updates:
            slide.image_prompt = updates['image_prompt']
        if 'layout_type' in updates:
            slide.layout_type = updates['layout_type']
        if 'design_notes' in updates:
            slide.design_notes = updates['design_notes']

        return jsonify({'success': True, 'message': 'Slide updated successfully'})

    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/add_slide', methods=['POST'])
def add_slide():
    """Add new slide to presentation"""
    global current_plan

    try:
        data = request.get_json()
        position = data.get('position', len(current_plan.slides))

        new_slide = SlideContent(
            title="New Slide",
            subtitle="",
            bullet_points=["New point 1", "New point 2"],
            speaker_notes="Add your speaker notes here",
            image_prompt="professional concept image",
            layout_type="content"
        )

        current_plan.slides.insert(position, new_slide)

        return jsonify({'success': True, 'message': 'Slide added successfully'})

    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/delete_slide', methods=['POST'])
def delete_slide():
    """Delete slide from presentation"""
    global current_plan

    try:
        data = request.get_json()
        slide_index = data.get('slide_index')

        if current_plan is None or slide_index >= len(current_plan.slides):
            return jsonify({'success': False, 'error': 'Invalid slide index'})

        del current_plan.slides[slide_index]

        return jsonify({'success': True, 'message': 'Slide deleted successfully'})

    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/generate_image', methods=['POST'])
def generate_image():
    """Generate image for specific slide"""
    global generator

    try:
        data = request.get_json()
        image_prompt = data.get('prompt', '')
        style = data.get('style', 'professional')

        initialize_generator()

        # Generate image using our AI services
        image_result = generator.generate_slide_image(image_prompt, style)

        if image_result:
            return jsonify({
                'success': True,
                'image_url': image_result['url'],
                'credit': image_result['credit']
            })
        else:
            return jsonify({
                'success': False,
                'error': 'Failed to generate image'
            })

    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/get_ai_suggestions', methods=['POST'])
def get_ai_suggestions():
    """Get AI suggestions for slide improvement"""
    global generator

    try:
        data = request.get_json()
        slide_content = data.get('slide_content', '')
        feedback_type = data.get('type', 'improve')  # improve, rewrite, enhance

        initialize_generator()

        if feedback_type == 'improve':
            prompt = f"""
            Improve this slide content for a professional presentation:
            {slide_content}

            Provide 3 specific improvement suggestions:
            1. Content enhancement
            2. Visual/design suggestion
            3. Engagement improvement
            """
        elif feedback_type == 'rewrite':
            prompt = f"""
            Rewrite this slide content to be more engaging and professional:
            {slide_content}

            Provide alternative versions focusing on clarity and impact.
            """
        else:  # enhance
            prompt = f"""
            Enhance this slide with additional supporting points:
            {slide_content}

            Add relevant bullet points and speaker notes.
            """

        suggestion = generator.use_openrouter_llm(prompt, "anthropic/claude-3.5-sonnet")

        return jsonify({
            'success': True,
            'suggestion': suggestion
        })

    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/export_ppt', methods=['POST'])
def export_ppt():
    """Export presentation to PowerPoint"""
    global current_plan, generator

    try:
        if current_plan is None:
            return jsonify({'success': False, 'error': 'No presentation to export'})

        initialize_generator()

        # Create temporary file
        with tempfile.NamedTemporaryFile(suffix='.pptx', delete=False) as temp_file:
            temp_path = temp_file.name

        # Generate PowerPoint file
        output_path = generator.create_presentation(current_plan, temp_path)

        return send_file(
            output_path,
            as_attachment=True,
            download_name=f"{current_plan.title.replace(' ', '_')}.pptx",
            mimetype='application/vnd.openxmlformats-officedocument.presentationml.presentation'
        )

    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/export_json')
def export_json():
    """Export presentation data as JSON"""
    global current_plan

    try:
        if current_plan is None:
            return jsonify({'success': False, 'error': 'No presentation to export'})

        presentation_data = {
            'title': current_plan.title,
            'subtitle': current_plan.subtitle,
            'target_audience': current_plan.target_audience,
            'theme_colors': current_plan.theme_colors,
            'design_style': current_plan.design_style,
            'slides': [asdict(slide) for slide in current_plan.slides]
        }

        return jsonify({
            'success': True,
            'data': presentation_data
        })

    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

def open_browser():
    """Open browser to preview interface"""
    webbrowser.open('http://127.0.0.1:5000')

def run_preview_server(port=5000, debug=False):
    """Start the web preview server"""
    print(f"🌐 Starting presentation preview server on http://127.0.0.1:{port}")
    print("📋 Upload your content and review slides before exporting!")

    # Open browser after a short delay
    Timer(1.5, open_browser).start()

    app.run(host='127.0.0.1', port=port, debug=debug)

if __name__ == '__main__':
    run_preview_server(debug=True)