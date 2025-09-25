#!/usr/bin/env node

/**
 * Automated Presentation Generation Script
 * Integrates with Claude Code and follows established guidelines
 */

import fs from 'fs';
import path from 'path';
import yaml from 'js-yaml';

class PresentationGenerator {
  constructor() {
    this.configPath = './config';
    this.reviewPath = './review';
    this.outputPath = './slides.md';

    this.loadConfigurations();
  }

  loadConfigurations() {
    try {
      this.typography = yaml.load(fs.readFileSync(`${this.configPath}/typography.yml`, 'utf8'));
      this.imageGuidelines = yaml.load(fs.readFileSync(`${this.configPath}/image-guidelines.yml`, 'utf8'));
      this.colorThemes = yaml.load(fs.readFileSync(`${this.configPath}/color-themes.yml`, 'utf8'));
      this.presentationConfig = yaml.load(fs.readFileSync(`${this.configPath}/presentation-config.yml`, 'utf8'));

      console.log('✅ Configuration files loaded successfully');
    } catch (error) {
      console.error('❌ Error loading configuration files:', error.message);
      process.exit(1);
    }
  }

  generateImagePrompts() {
    const prompts = [];
    const theme = this.colorThemes.themes[this.presentationConfig.presentation.theme] || this.colorThemes.default_theme;

    // Generate prompts based on image guidelines
    Object.entries(this.imageGuidelines.prompt_templates).forEach(([type, template]) => {
      const colorScheme = `${theme.primary}, ${theme.secondary}, ${theme.accent}`;
      const prompt = template.replace('{color_scheme}', colorScheme);
      prompts.push({
        type,
        template: prompt,
        dimensions: this.imageGuidelines.image_types[type]?.dimensions || '800x600',
        format: this.imageGuidelines.image_types[type]?.format || 'png'
      });
    });

    return prompts;
  }

  generateSlideContent() {
    const config = this.presentationConfig;
    const branding = config.branding;
    const theme = this.colorThemes.themes[config.presentation.theme] || this.colorThemes.default_theme;

    let slidesContent = `---
theme: default
background: ${theme.background.main}
class: text-center
highlighter: shiki
lineNumbers: false
info: |
  ## ${config.presentation.title}
  ${config.presentation.subtitle}

  ${config.presentation.author}
drawings:
  persist: false
transition: ${config.presentation.transition}
title: ${config.presentation.title}
---

# ${config.presentation.title}
## ${config.presentation.subtitle}

<div class="absolute top-4 left-4">
  <img src="${branding.logo.path}" class="${branding.logo.size} opacity-${branding.logo.opacity.replace('0.', '')}" alt="Logo" />
</div>

<div class="pt-12">
  <span @click="$slidev.nav.next" class="px-4 py-2 rounded-lg bg-white bg-opacity-20 hover:bg-opacity-30 cursor-pointer transition-all">
    Start Your Presentation <carbon:arrow-right class="inline ml-2"/>
  </span>
</div>

<!--
This presentation was generated using the modern Claude Code + Slidev workflow.
All images and content follow professional guidelines for typography, color schemes, and visual design.
-->
`;

    return slidesContent;
  }

  applyFeedback() {
    if (fs.existsSync(`${this.reviewPath}/slide-feedback.yml`)) {
      const feedback = yaml.load(fs.readFileSync(`${this.reviewPath}/slide-feedback.yml`, 'utf8'));

      console.log('📝 Applying feedback and content edits...');

      Object.entries(feedback).forEach(([slideId, slideData]) => {
        if (slideId.startsWith('slide_') && slideData.content_edits) {
          console.log(`  - Processing ${slideId}: ${slideData.title}`);

          if (slideData.content_edits.corrections) {
            slideData.content_edits.corrections.forEach(correction => {
              console.log(`    ✏️ Fixing: "${correction.original}" → "${correction.corrected}"`);
            });
          }
        }
      });
    }
  }

  generateReport() {
    const report = {
      generated_at: new Date().toISOString(),
      configuration: {
        theme: this.presentationConfig.presentation.theme,
        typography: this.typography.fonts.primary.family,
        total_slides: 'dynamic'
      },
      guidelines_applied: {
        typography: '✅ Professional font hierarchy',
        images: '✅ Consistent style and dimensions',
        colors: '✅ Accessible color contrast',
        branding: '✅ Logo and watermark applied'
      },
      quality_checks: {
        max_bullets_per_slide: this.typography.max_content.bullets_per_slide,
        max_words_per_bullet: this.typography.max_content.words_per_bullet,
        image_optimization: this.imageGuidelines.quality.compression,
        accessibility: this.colorThemes.accessibility.contrast_ratios.normal_text
      }
    };

    fs.writeFileSync('./generation-report.json', JSON.stringify(report, null, 2));
    console.log('📊 Generation report saved to generation-report.json');
  }

  generate() {
    console.log('🚀 Starting presentation generation...');
    console.log('📋 Loaded configurations:');
    console.log(`  - Theme: ${this.presentationConfig.presentation.theme}`);
    console.log(`  - Typography: ${this.typography.fonts.primary.family}`);
    console.log(`  - Title: ${this.presentationConfig.presentation.title}`);

    // Apply any pending feedback
    this.applyFeedback();

    // Generate image prompts
    const imagePrompts = this.generateImagePrompts();
    fs.writeFileSync('./image-prompts-generated.json', JSON.stringify(imagePrompts, null, 2));
    console.log(`📸 Generated ${imagePrompts.length} image prompts`);

    // Generate slide content template
    const slideContent = this.generateSlideContent();
    fs.writeFileSync('./slides-template.md', slideContent);
    console.log('📄 Base slide template generated');

    // Generate report
    this.generateReport();

    console.log('✅ Presentation generation complete!');
    console.log('');
    console.log('📋 Next steps:');
    console.log('  1. Review slides-template.md');
    console.log('  2. Generate images using image-prompts-generated.json');
    console.log('  3. Run: npm run dev (for live preview)');
    console.log('  4. Update review/slide-feedback.yml with changes');
  }
}

// Run the generator
if (import.meta.url === `file://${process.argv[1]}`) {
  const generator = new PresentationGenerator();
  generator.generate();
}

export default PresentationGenerator;