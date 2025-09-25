# 🎯 Complete Presentation Workflow Guide
## From Zero to Professional Slides in Minutes

> **For someone completely new to the system - no prior knowledge required**

## 📦 Initial Setup

### Step 1: Get the Repository
```bash
# Clone the repository
git clone https://github.com/vivmagarwal/claude-code-presentation.git
cd claude-code-presentation

# Install dependencies
npm install
```

### Step 2: Understand the Project Structure
```
claude-code-presentation/
├── planning/                     # 📋 HUMAN-FRIENDLY PLANNING
│   └── presentation-plan.yml     # ← EDIT THIS FILE (main planning)
│
├── config/                       # ⚙️ PROFESSIONAL GUIDELINES
│   ├── typography.yml            # Font rules & text hierarchy
│   ├── color-themes.yml          # Professional color schemes
│   ├── image-guidelines.yml      # AI image generation standards
│   └── brand-settings.yml        # Logo, backgrounds, navigation
│
├── review/                       # 🔄 FEEDBACK & COLLABORATION
│   └── slide-feedback.yml        # Content review & suggestions
│
├── public/                       # 🖼️ IMAGES & ASSETS
│   ├── darren-hardy-logo.png     # Your brand logo
│   └── [generated-images]        # AI-generated slide images
│
├── scripts/                      # 🤖 AUTOMATION
│   └── convert-plan-to-slides.js # Converts planning → slides.md
│
├── slides.md                     # 📄 GENERATED SLIDES (auto-created)
└── README.md                     # This documentation
```

---

## 🚀 Creating Your First Presentation

### Step 1: Plan Your Presentation (Human-Friendly)

**Edit the file: `planning/presentation-plan.yml`**

This is the ONLY file you need to edit to create your presentation. It's designed to be human-readable with clear explanations.

```yaml
# Basic Information - EDIT THESE
presentation_info:
  title: "Your Amazing Presentation"
  subtitle: "Your compelling subtitle here"
  topic: "Your presentation topic"
  audience: "Who will watch this?"
  duration: "How long is it?"
  presenter_notes: "Any special instructions"

# Slide Planning - EDIT EACH SLIDE
slides:
  slide_01:
    type: "title_slide"
    title: "Your Title Here"
    subtitle: "Your Subtitle Here"

    layout_explanation: "This is what the slide will look like"

    visual_strategy:
      background: "What background do you want?"
      logo: "Your logo filename"

    human_notes: "Why this slide? What's the purpose?"
```

**⭐ Key sections to customize:**

1. **presentation_info**: Basic details about your presentation
2. **slides**: Each slide with clear explanations of:
   - **Content**: What text/bullet points to show
   - **Layout**: How the slide should look
   - **Visual strategy**: What images/backgrounds you want
   - **Human notes**: Why this slide exists, what it should accomplish

### Step 2: Convert Planning to Slides

Run this command to automatically generate your slides:

```bash
npm run plan
```

**What this does:**
- Reads your human-friendly `presentation-plan.yml`
- Applies professional guidelines (fonts, colors, layouts)
- Creates technical `slides.md` file
- Generates image prompts for AI generation
- Creates a conversion report

**Output files:**
- `slides.md` - Your presentation (ready to view)
- `planning/image-prompts.json` - AI prompts for missing images
- `planning/conversion-report.json` - What was generated

### Step 3: Preview Your Presentation

```bash
npm run dev
```

**This opens:**
- **Main presentation**: http://localhost:3030
- **Presenter mode**: http://localhost:3030/presenter (with speaker notes)
- **Overview mode**: http://localhost:3030/overview (all slides at once)

**Live editing**: Any changes you make will appear instantly in your browser!

### Step 4: Generate Images (If Needed)

If your slides reference images that don't exist, you'll need to:

1. **Check** `planning/image-prompts.json` for required images
2. **Generate** using AI tools (Claude Code, Midjourney, etc.) with the provided prompts
3. **Save** images to `public/` folder with the correct filenames
4. **Refresh** your browser to see the images

### Step 5: Review and Iterate

1. **Preview** your presentation at http://localhost:3030
2. **Make changes** to `planning/presentation-plan.yml`
3. **Re-run** `npm run plan` to update slides
4. **Repeat** until perfect

---

## 🎨 Customization Options

### Change Colors/Theme

Edit `config/color-themes.yml`:
```yaml
default_theme:
  primary: "#your-color"
  secondary: "#your-color"
  accent: "#your-color"
```

### Add Your Logo

1. **Save** your logo as `public/your-logo.png`
2. **Edit** `config/brand-settings.yml`:
```yaml
logo:
  primary:
    path: "/your-logo.png"
```

### Customize Fonts

Edit `config/typography.yml`:
```yaml
fonts:
  primary:
    family: "Your Font, sans-serif"
```

---

## 📋 Example: Creating a Business Presentation

### Step 1: Edit `planning/presentation-plan.yml`

```yaml
presentation_info:
  title: "Q4 Business Review"
  subtitle: "Achievements and 2024 Strategy"
  topic: "Business performance and strategic planning"
  audience: "Executive team and stakeholders"
  duration: "20 minutes"

slides:
  slide_01:
    type: "title_slide"
    title: "Q4 Business Review"
    subtitle: "Achievements and 2024 Strategy"
    layout_explanation: "Clean title slide with company branding"
    visual_strategy:
      background: "Corporate blue gradient"
      logo: "company-logo.png"
    human_notes: "Set professional tone, establish quarterly focus"

  slide_02:
    type: "bio_slide"
    title: "Executive Summary"
    subtitle: "Key Highlights"
    layout_explanation: "Bullet points left, supporting chart right"
    content:
      main_points:
        - "Revenue increased 23% over Q3"
        - "Customer satisfaction reached 94%"
        - "Launched 3 new product features"
        - "Team grew by 15 people"
        - "Market share expanded in EMEA"
    visual_strategy:
      main_image: "q4-performance-chart.png"
      image_style: "Professional business chart, clean design"
    human_notes: "Quick wins upfront to build confidence in our performance"
```

### Step 2: Generate and Preview

```bash
npm run plan  # Convert planning to slides
npm run dev   # Preview at localhost:3030
```

### Step 3: Add Your Logo

```bash
# Save your company logo
cp /path/to/company-logo.png public/
```

### Step 4: Generate Missing Images

Check `planning/image-prompts.json` and use the prompts to generate:
- Q4 performance chart
- Any other required visuals

---

## 🔄 Collaboration Workflow

### For Teams Working Together

1. **Planner** edits `planning/presentation-plan.yml`
2. **Reviewer** adds feedback to `review/slide-feedback.yml`
3. **Designer** generates images based on prompts
4. **Presenter** uses live preview for rehearsal

### Sharing Your Work

```bash
# Share live preview
npm run dev
# Then share: http://your-ip:3030

# Or build static version
npm run build
# Upload dist/ folder to any web host
```

---

## 🎯 Common Commands Reference

| Command | Purpose | When to Use |
|---------|---------|-------------|
| `npm install` | Install dependencies | First time setup |
| `npm run plan` | Convert planning → slides | After editing planning file |
| `npm run dev` | Live preview | During editing/rehearsal |
| `npm run build` | Create static files | For final deployment |
| `npm run export` | Export to PDF/PNG | For sharing offline |

---

## 🆘 Troubleshooting

### "Images not showing"
- Check `public/` folder has the referenced image files
- Verify filenames match exactly (case-sensitive)
- Look at `planning/image-prompts.json` for required images

### "Slides look wrong"
- Re-run `npm run plan` after editing planning file
- Check browser console for errors
- Verify YAML syntax in planning file

### "Server won't start"
- Run `npm install` to ensure dependencies are installed
- Check that port 3030 isn't already in use
- Try `npm run dev` again

### "Changes not appearing"
- Save your planning file
- Re-run `npm run plan`
- Refresh browser (or wait for auto-refresh)

---

## 🎓 Learning Path

### Beginner (5 minutes)
1. Edit basic info in `presentation-plan.yml`
2. Run `npm run plan && npm run dev`
3. View your presentation

### Intermediate (15 minutes)
1. Customize colors in `config/color-themes.yml`
2. Add your logo to `public/` and update `config/brand-settings.yml`
3. Create custom slide content with images

### Advanced (30 minutes)
1. Set up team collaboration with `review/slide-feedback.yml`
2. Create custom image generation prompts
3. Deploy to static hosting for public sharing

---

## 🚀 Publishing Your Repository

If you want to create your own copy of this system:

```bash
# Initialize git repository
git init

# Add all files
git add .

# Create initial commit
git commit -m "Initial commit: Modern presentation system with human-friendly workflow"

# Set main branch
git branch -M main

# Add your GitHub repository (replace with your own)
git remote add origin git@github.com:yourusername/your-presentation-repo.git

# Push to GitHub
git push -u origin main
```

---

## 🎯 System Features

### ✅ What This System Provides

- **Human-Friendly Planning**: Edit presentations in plain English
- **Professional Design**: Automated typography, colors, and layouts
- **AI Image Generation**: Prompts for consistent visual content
- **Live Preview**: Real-time editing with hot reload
- **Collaboration Tools**: Review system for teams
- **Modern Tech Stack**: Slidev + Vue.js + TailwindCSS
- **Export Options**: PDF, PNG, static websites
- **Version Control**: Git-based workflow
- **Quality Assurance**: Built-in guidelines and validation

### 🎨 Professional Standards

- **Typography**: Inter font family with consistent hierarchy
- **Colors**: WCAG 2.1 AA compliant with corporate themes
- **Images**: High-resolution, optimized, consistent style
- **Layout**: Responsive design that works on all devices
- **Branding**: Centralized logo and brand settings
- **Performance**: Fast loading, optimized for web delivery

---

**🎉 That's it! You now have a professional presentation system that rivals enterprise tools, powered by AI and modern web technologies.**

**Need help?** The human-friendly planning file (`planning/presentation-plan.yml`) has extensive comments and examples to guide you through each step.