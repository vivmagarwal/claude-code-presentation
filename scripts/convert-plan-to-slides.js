#!/usr/bin/env node

/**
 * Convert Human-Friendly Planning to Slidev Markdown
 * Transforms presentation-plan.yml into slides.md with proper formatting
 */

import fs from 'fs';
import yaml from 'js-yaml';

class PlanToSlidesConverter {
  constructor() {
    this.planPath = './planning/presentation-plan.yml';
    this.configPath = './config';
    this.outputPath = './slides.md';

    this.loadPlan();
    this.loadConfigs();
  }

  loadPlan() {
    try {
      this.plan = yaml.load(fs.readFileSync(this.planPath, 'utf8'));
      console.log('📋 Loaded presentation plan');
    } catch (error) {
      console.error('❌ Error loading presentation plan:', error.message);
      process.exit(1);
    }
  }

  loadConfigs() {
    try {
      this.colorThemes = yaml.load(fs.readFileSync(`${this.configPath}/color-themes.yml`, 'utf8'));
      this.brandSettings = yaml.load(fs.readFileSync(`${this.configPath}/brand-settings.yml`, 'utf8'));
      this.typography = yaml.load(fs.readFileSync(`${this.configPath}/typography.yml`, 'utf8'));

      console.log('⚙️ Loaded configuration files');
    } catch (error) {
      console.error('❌ Error loading config files:', error.message);
      process.exit(1);
    }
  }

  generateFrontMatter() {
    const info = this.plan.presentation_info;
    const theme = this.colorThemes.default_theme;

    return `---
theme: default
background: ${theme.background.main}
class: text-center
highlighter: shiki
lineNumbers: false
info: |
  ## ${info.title}
  ${info.subtitle}

  Topic: ${info.topic}
  Duration: ${info.duration}
  Audience: ${info.audience}

  Generated from human-friendly planning with Claude Code AI + Slidev
drawings:
  persist: false
transition: ${this.brandSettings.transitions.default}
title: ${info.title}
mdc: true
---`;
  }

  generateSlideContent(slideData, slideNumber) {
    const logo = this.brandSettings.logo.primary;
    let slideContent = '';

    // Add logo to every slide except title
    if (slideNumber > 1) {
      slideContent += `\n<div class="absolute ${logo.position.y} ${logo.position.x}">\n  <img src="${logo.path}" class="${logo.size} ${logo.opacity}" alt="${logo.alt_text}" />\n</div>\n`;
    }

    switch (slideData.type) {
      case 'title_slide':
        slideContent += this.generateTitleSlide(slideData);
        break;
      case 'bio_slide':
        slideContent += this.generateBioSlide(slideData);
        break;
      case 'concept_slide':
        slideContent += this.generateConceptSlide(slideData);
        break;
      case 'principle_slide':
        slideContent += this.generatePrincipleSlide(slideData);
        break;
      case 'formula_slide':
        slideContent += this.generateFormulaSlide(slideData);
        break;
      case 'system_slide':
        slideContent += this.generateSystemSlide(slideData);
        break;
      case 'methodology_slide':
        slideContent += this.generateMethodologySlide(slideData);
        break;
      case 'principles_slide':
        slideContent += this.generatePrinciplesSlide(slideData);
        break;
      case 'practical_slide':
        slideContent += this.generatePracticalSlide(slideData);
        break;
      case 'action_slide':
        slideContent += this.generateActionSlide(slideData);
        break;
      case 'closing_slide':
        slideContent += this.generateClosingSlide(slideData);
        break;
      default:
        slideContent += this.generateGenericSlide(slideData);
    }

    // Add speaker notes
    if (slideData.human_notes) {
      slideContent += `\n\n<!--\nSpeaker Notes: ${slideData.human_notes}\n\nVisual Strategy: ${slideData.visual_strategy.background || 'Standard corporate gradient'}\nLayout: ${slideData.layout_explanation}\n-->`;
    }

    return slideContent;
  }

  generateTitleSlide(slide) {
    const logo = this.brandSettings.logo.primary;

    return `
# ${slide.title}
## ${slide.subtitle}

<div class="absolute ${logo.position.y} ${logo.position.x}">
  <img src="${logo.path}" class="${logo.size} ${logo.opacity}" alt="${logo.alt_text}" />
</div>

<div class="pt-12">
  <span @click="$slidev.nav.next" class="px-4 py-2 rounded-lg bg-white bg-opacity-20 hover:bg-opacity-30 cursor-pointer transition-all">
    Start Your Transformation Journey <carbon:arrow-right class="inline ml-2"/>
  </span>
</div>

<div class="abs-br m-6 flex gap-2">
  <button @click="$slidev.nav.openInEditor()" title="Open in Editor">
    <carbon:edit />
  </button>
  <a href="https://github.com/slidevjs/slidev" target="_blank" alt="GitHub"
    class="text-xl slidev-icon-btn opacity-50 !border-none !hover:text-white">
    <carbon:logo-github />
  </a>
</div>`;
  }

  generateBioSlide(slide) {
    const imageName = this.generateImageFileName(slide, 'portrait');

    return `
---
layout: image-right
image: /${imageName}
---

# ${slide.title}

<div class="text-left">

## ${slide.subtitle}

${slide.content.main_points.map(point => `- **${point.split(' ')[0]} ${point.split(' ')[1] || ''}** ${point.split(' ').slice(2).join(' ')}`).join('\n')}

<div class="mt-8 p-4 bg-blue-600 bg-opacity-20 rounded-lg">
  <h3 class="text-orange-400 font-bold">"${slide.content.key_quote}"</h3>
</div>

</div>`;
  }

  generateConceptSlide(slide) {
    return `
---
layout: center
class: text-center
---

# ${slide.title}

<div class="text-6xl text-orange-400 font-bold mb-8">
${slide.content.hero_stat}
</div>

<div class="grid grid-cols-3 gap-8 mt-12">

${slide.content.supporting_points.map((point, index) => {
  const [title, description] = point.split(': ');
  const colors = ['blue-300', 'blue-300', 'blue-300'];
  return `<div class="p-6 bg-white bg-opacity-10 rounded-xl">
  <h3 class="text-${colors[index]} font-bold text-xl mb-4">${title}</h3>
  <p>${description}</p>
</div>`;
}).join('\n\n')}

</div>`;
  }

  generatePrincipleSlide(slide) {
    const imageName = this.generateImageFileName(slide, 'diagram');

    return `
---
layout: two-cols
---

# ${slide.title}

<div class="mt-8">

## ${slide.subtitle}

${slide.content.main_points.map(point => `- **${point.split(' ').slice(0,2).join(' ')}** ${point.split(' ').slice(2).join(' ')}`).join('\n')}

<div class="mt-8 p-4 bg-red-500 bg-opacity-20 rounded-lg">
  <p class="font-bold text-red-300">"${slide.content.power_quote}"</p>
</div>

</div>

::right::

<div class="pl-8">

<img src="/${imageName}" class="w-full rounded-lg shadow-2xl" alt="${slide.title} Chart" />

<div class="mt-6 text-center">
  <h3 class="text-orange-400 font-bold">The Choice Point</h3>
  <p class="text-sm opacity-80">Every moment you choose your response</p>
</div>

</div>`;
  }

  generateFormulaSlide(slide) {
    return `
---
layout: center
---

# ${slide.title}

<div class="text-4xl font-bold text-center mb-12">
  <span class="text-blue-300">Right Choices</span> +
  <span class="text-orange-400">Consistency</span> +
  <span class="text-green-400">Time</span> =
  <span class="text-yellow-400">Results</span>
</div>

<div class="grid grid-cols-2 gap-8">

<div class="space-y-6">
${slide.content.principle_cards.slice(0,2).map((card, index) => {
  const colors = ['blue-600', 'orange-600'];
  return `  <div class="p-4 bg-${colors[index]} bg-opacity-20 rounded-lg">
    <h3 class="font-bold text-${colors[index].replace('600', '300')}">${card.title}</h3>
    <p class="text-sm">${card.description}</p>
  </div>`;
}).join('\n\n')}
</div>

<div class="space-y-6">
${slide.content.principle_cards.slice(2,4).map((card, index) => {
  const colors = ['green-600', 'yellow-600'];
  return `  <div class="p-4 bg-${colors[index]} bg-opacity-20 rounded-lg">
    <h3 class="font-bold text-${colors[index].replace('600', '300')}">${card.title}</h3>
    <p class="text-sm">${card.description}</p>
  </div>`;
}).join('\n\n')}
</div>

</div>`;
  }

  generateSystemSlide(slide) {
    const imageName = this.generateImageFileName(slide, 'diagram');

    return `
---
layout: image-left
image: /${imageName}
---

# ${slide.title}

<div class="text-left pl-8">

## ${slide.subtitle}

${slide.content.core_concepts.map(concept => `- **${concept.split(' ').slice(0,2).join(' ')}** ${concept.split(' ').slice(2).join(' ')}`).join('\n')}

<div class="mt-8 space-y-4">

${slide.content.action_steps.map((step, index) => {
  const colors = ['green-400', 'blue-400', 'orange-400'];
  return `<div class="flex items-center space-x-4">
  <div class="w-4 h-4 bg-${colors[index]} rounded-full"></div>
  <span>**${step.split(' - ')[0]}** - ${step.split(' - ')[1]}</span>
</div>`;
}).join('\n\n')}

</div>

</div>`;
  }

  generateMethodologySlide(slide) {
    return `
---
layout: two-cols
---

# ${slide.title}

<div class="mt-8">

## ${slide.subtitle}

${slide.content.key_principles.map(principle => `- **${principle.split(' ').slice(0,2).join(' ')}** ${principle.split(' ').slice(2).join(' ')}`).join('\n')}

<div class="mt-8 p-4 bg-purple-600 bg-opacity-20 rounded-lg">
  <h3 class="text-purple-300 font-bold">90-Day Sprints</h3>
  <p class="text-sm">Break big goals into quarterly milestones</p>
</div>

</div>

::right::

<div class="pl-8 space-y-6">

${slide.content.smart_er_components.map((component, index) => {
  const gradients = [
    'from-blue-500 to-purple-600',
    'from-green-500 to-blue-500',
    'from-orange-500 to-red-500',
    'from-purple-500 to-pink-500'
  ];
  return `<div class="p-4 bg-gradient-to-r ${gradients[index]} rounded-lg text-white">
  <h4 class="font-bold">${component.split(': ')[0]}</h4>
  <p class="text-sm opacity-90">${component.split(': ')[1]}</p>
</div>`;
}).join('\n\n')}

</div>`;
  }

  generatePrinciplesSlide(slide) {
    return `
---
layout: center
class: text-center
---

# ${slide.title}

<div class="grid grid-cols-2 gap-12 mt-12">

${slide.content.leadership_principles.slice(0,2).map((principle, index) => {
  const colors = ['blue-300', 'green-300'];
  return `<div class="space-y-6">
  <div class="p-6 bg-white bg-opacity-10 rounded-xl">
    <h3 class="text-${colors[index]} font-bold text-xl mb-3">${principle.title}</h3>
    <p>${principle.description}</p>
  </div>
</div>`;
}).join('\n\n')}

${slide.content.leadership_principles.slice(2,4).map((principle, index) => {
  const colors = ['orange-300', 'purple-300'];
  return `<div class="space-y-6">
  <div class="p-6 bg-white bg-opacity-10 rounded-xl">
    <h3 class="text-${colors[index]} font-bold text-xl mb-3">${principle.title}</h3>
    <p>${principle.description}</p>
  </div>
</div>`;
}).join('\n\n')}

</div>

<div class="mt-8 text-2xl font-bold text-yellow-400">
"${slide.content.signature_quote}"
</div>`;
  }

  generatePracticalSlide(slide) {
    const imageName = this.generateImageFileName(slide, 'lifestyle');

    return `
---
layout: image-right
image: /${imageName}
---

# ${slide.title}

<div class="text-left">

## ${slide.subtitle}

${slide.content.morning_habits.map(habit => `- **${habit.split(' ')[0]} ${habit.split(' ')[1] || ''}** ${habit.split(' ').slice(2).join(' ')}`).join('\n')}

<div class="mt-8 p-4 bg-gradient-to-r from-yellow-400 to-orange-500 rounded-lg text-black">
  <h3 class="font-bold">${slide.content.call_to_action}</h3>
</div>

<div class="mt-4 text-sm opacity-80">
  <p><strong>Success Tip:</strong> ${slide.content.success_tip}</p>
</div>

</div>`;
  }

  generateActionSlide(slide) {
    return `
---
layout: center
class: text-center
---

# ${slide.title}

<div class="text-5xl font-bold mb-12">
  <span class="text-transparent bg-clip-text bg-gradient-to-r from-blue-400 via-purple-500 to-orange-500">
    ${slide.subtitle}
  </span>
</div>

<div class="grid grid-cols-2 gap-8">

${slide.content.action_steps.slice(0,2).map((step, index) => {
  const colors = ['green-600', 'blue-600'];
  return `<div class="space-y-4">
  <div class="p-4 bg-${colors[index]} bg-opacity-20 rounded-lg">
    <h3 class="font-bold text-${colors[index].replace('600', '300')}">${step.title}</h3>
    <p class="text-sm">${step.description}</p>
  </div>
</div>`;
}).join('\n\n')}

${slide.content.action_steps.slice(2,4).map((step, index) => {
  const colors = ['purple-600', 'orange-600'];
  return `<div class="space-y-4">
  <div class="p-4 bg-${colors[index]} bg-opacity-20 rounded-lg">
    <h3 class="font-bold text-${colors[index].replace('600', '300')}">${step.title}</h3>
    <p class="text-sm">${step.description}</p>
  </div>
</div>`;
}).join('\n\n')}

</div>

<div class="mt-12">
  <button class="px-8 py-4 bg-gradient-to-r from-purple-500 to-blue-600 rounded-lg text-white font-bold text-xl hover:scale-105 transform transition-all">
    ${slide.content.main_cta}
  </button>
</div>`;
  }

  generateClosingSlide(slide) {
    return `
---
layout: center
class: text-center
---

# ${slide.title}

<div class="text-2xl mb-8">${slide.subtitle}</div>

<div class="text-lg opacity-80 mb-8">
  ${slide.content.closing_message}
</div>

<div class="space-y-4">
${slide.content.resources.map(resource => `  <div class="text-xl text-blue-400">${resource}</div>`).join('\n')}
</div>

<div class="mt-12 text-sm opacity-60">
  ${slide.content.attribution}
</div>`;
  }

  generateImageFileName(slide, type) {
    const slideNum = slide.title.toLowerCase().replace(/[^a-z0-9]/g, '-').substring(0, 15);
    const typeMap = {
      'portrait': 'success-mindset.png',
      'diagram': 'responsibility-chart.png',
      'lifestyle': 'morning-routine.png',
      'infographic': 'compound-effect-chart.png'
    };

    return typeMap[type] || `${slideNum}-${type}.png`;
  }

  generateImagePrompts() {
    const prompts = [];

    Object.values(this.plan.slides).forEach((slide, index) => {
      if (slide.visual_strategy && slide.visual_strategy.main_image) {
        const slideNumber = String(index + 1).padStart(2, '0');
        prompts.push({
          slide: slideNumber,
          title: slide.title,
          description: slide.visual_strategy.main_image,
          style: slide.visual_strategy.image_style || 'professional corporate style',
          layout_context: slide.layout_explanation,
          human_notes: slide.human_notes
        });
      }
    });

    return prompts;
  }

  convert() {
    console.log('🔄 Converting human-friendly plan to Slidev markdown...');

    let slidesContent = this.generateFrontMatter();

    // Generate each slide
    Object.entries(this.plan.slides).forEach(([slideId, slideData], index) => {
      console.log(`  📄 Processing ${slideId}: ${slideData.title}`);
      slidesContent += '\n\n';
      slidesContent += this.generateSlideContent(slideData, index + 1);
    });

    // Write slides.md
    fs.writeFileSync(this.outputPath, slidesContent);
    console.log(`✅ Generated ${this.outputPath}`);

    // Generate image prompts
    const imagePrompts = this.generateImagePrompts();
    fs.writeFileSync('./planning/image-prompts.json', JSON.stringify(imagePrompts, null, 2));
    console.log(`📸 Generated ${imagePrompts.length} image prompts in ./planning/image-prompts.json`);

    // Generate conversion report
    const report = {
      converted_at: new Date().toISOString(),
      source: this.planPath,
      output: this.outputPath,
      total_slides: Object.keys(this.plan.slides).length,
      presentation_info: this.plan.presentation_info,
      visual_guidelines: this.plan.global_visual_guidelines
    };

    fs.writeFileSync('./planning/conversion-report.json', JSON.stringify(report, null, 2));
    console.log('📊 Conversion report saved');

    console.log('\n🎯 Next Steps:');
    console.log('  1. Review generated slides.md');
    console.log('  2. Generate images using ./planning/image-prompts.json');
    console.log('  3. Run: npm run dev (for live preview)');
    console.log('  4. Edit ./planning/presentation-plan.yml for changes');
    console.log('  5. Re-run this script to regenerate');
  }
}

// Run the converter
if (import.meta.url === `file://${process.argv[1]}`) {
  const converter = new PlanToSlidesConverter();
  converter.convert();
}

export default PlanToSlidesConverter;