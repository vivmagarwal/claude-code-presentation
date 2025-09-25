# 🚀 Modern Presentation Workflow 2024

## **Architecture: Claude Code + Slidev + AI Images**

### **Why This Stack?**
- **Slidev**: Best-in-class markdown presentations with live preview
- **Claude Code**: Primary AI for content planning and image generation
- **Vite HMR**: Instant hot module reload for real-time editing
- **Static Hosting**: Deploy anywhere (Netlify, Vercel, GitHub Pages)
- **No PowerPoint**: Pure web-based, modern approach

---

## **🏗️ System Components**

### **1. Content Planning (Claude Code)**
- Analyzes raw content using MCP servers
- Creates slide structure and flow
- Generates compelling titles and bullet points
- Plans speaker notes and transitions
- Creates image prompts for each slide

### **2. Image Generation (Claude Code + APIs)**
- **Primary**: Claude Code's image generation capabilities
- **Fallback**: Ideogram for consistent visuals
- **Stock**: Unsplash/Pexels through Claude Code tools
- **Custom**: AI-generated images matching presentation theme

### **3. Live Preview (Slidev)**
- **Vite HMR**: Instant updates without page reload
- **Browser-based**: No desktop software needed
- **Interactive**: Vue components, animations, code highlighting
- **Export Options**: PDF, PNG, SPA, PPTX

### **4. Static Hosting (Vercel/Netlify)**
- **Continuous Deployment**: Auto-deploy on git push
- **Global CDN**: Fast loading worldwide
- **Custom Domains**: Professional URLs
- **HTTPS**: Secure presentations

---

## **📋 Complete Workflow**

### **Phase 1: Content Planning with Claude Code**

```
Prompt: "Create a presentation plan for [TOPIC] using Slidev markdown format. Include:
- Slide titles and structure
- Bullet points (6 words max each)
- Speaker notes for each slide
- Image prompts for visual content
- Suggested theme and color scheme"
```

**Claude Code Output:**
- Complete slide markdown structure
- Image generation prompts
- Speaker notes
- Theme recommendations
- Export instructions

### **Phase 2: Project Setup**

```bash
# Create new Slidev project
npm create slidev@latest my-presentation

# Navigate to project
cd my-presentation

# Install dependencies
npm install

# Start development server
npm run dev
```

**Result**: Live server at `localhost:3030` with instant preview

### **Phase 3: Content Implementation**

**File Structure:**
```
my-presentation/
├── slides.md          # Main presentation content
├── components/        # Custom Vue components
├── public/           # Images and assets
├── styles/           # Custom CSS
└── package.json      # Dependencies
```

**Sample slides.md:**
```markdown
---
theme: default
background: https://source.unsplash.com/1920x1080/?business
class: text-center
highlighter: shiki
lineNumbers: false
info: |
  ## Darren Hardy Success Blueprint
  Generated with Claude Code + Slidev
drawings:
  persist: false
transition: slide-left
title: The Darren Hardy Success Blueprint
---

# The Darren Hardy Success Blueprint
## Transforming Your Life Through Compound Actions

<div class="pt-12">
  <span @click="$slidev.nav.next" class="px-2 py-1 rounded cursor-pointer" hover="bg-white bg-opacity-10">
    Press Space for next page <carbon:arrow-right class="inline"/>
  </span>
</div>

---

# Who Is Darren Hardy?

<div class="grid grid-cols-2 gap-x-4">
<div>

## Background
- Former Publisher SUCCESS Magazine
- NY Times Bestselling Author
- Mentored by Jim Rohn
- Success Mentor to Millions

</div>
<div>

<img src="/darren-hardy-profile.jpg" class="w-80 rounded shadow" />

</div>
</div>

---

# The Compound Effect

<div class="text-4xl text-blue-600 mb-8">
1% Better Daily = 37x Better Yearly
</div>

## Core Principles

- **Small Smart Choices** over time
- **Consistency** beats intensity
- **Daily Disciplines** compound like interest
- Success is **boring** - it's routine

<img src="/compound-effect-chart.png" class="mt-8 w-full max-w-md mx-auto" />

---
layout: center
class: text-center
---

# Learn More

[Documentation](https://sli.dev) · [GitHub](https://github.com/slidevjs/slidev)
```

### **Phase 4: Image Integration**

**Using Claude Code for Images:**
```
Request: "Generate professional images for my Darren Hardy presentation:
1. Profile photo placeholder (corporate style)
2. Compound effect visualization chart
3. Success habits infographic
4. Goal achievement roadmap
5. Leadership principles diagram"
```

**Image Workflow:**
1. Claude Code generates images using available tools
2. Download images to `/public/` folder
3. Reference in slides: `<img src="/image-name.jpg" />`
4. Live preview updates automatically

### **Phase 5: Theme Customization**

**Custom styling in `style.css`:**
```css
:root {
  --slidev-theme-primary: #2563eb;
  --slidev-theme-secondary: #f59e0b;
  --slidev-theme-accent: #ef4444;
}

.slidev-layout {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
}

h1, h2, h3 {
  color: var(--slidev-theme-primary);
  font-weight: 700;
}

.slide-content {
  max-width: 900px;
  margin: 0 auto;
  padding: 2rem;
}
```

### **Phase 6: Interactive Preview & Editing**

**Live Editing Features:**
- ✅ **Instant Updates**: Edit markdown, see changes immediately
- ✅ **Component Preview**: Vue components render in real-time
- ✅ **Style Changes**: CSS updates without refresh
- ✅ **Image Swapping**: Drag-drop new images, instant preview
- ✅ **Mobile Preview**: Responsive design testing

**Browser Interface:**
- **Presentation Mode**: Full-screen slides
- **Presenter Mode**: Notes, timer, preview
- **Edit Mode**: Split screen markdown/preview
- **Overview Mode**: All slides thumbnails

### **Phase 7: Collaboration & Feedback**

**Sharing Options:**
- **Dev Server**: Share `localhost:3030` via tunnel
- **Build & Deploy**: Static site on Vercel/Netlify
- **Export**: PDF for offline review
- **GitHub**: Version control for team collaboration

**Feedback Loop:**
1. Share preview link with stakeholders
2. Collect feedback via comments/issues
3. Edit markdown files with changes
4. Changes appear instantly in browser
5. Iterate until perfect

### **Phase 8: Production Deployment**

**Static Build:**
```bash
# Build for production
npm run build

# Output in dist/ folder ready for hosting
```

**Deployment Options:**

**Vercel (Recommended for Next.js integration):**
```bash
# Install Vercel CLI
npm i -g vercel

# Deploy (first time)
vercel

# Auto-deploy on git push
# Connect GitHub repository in Vercel dashboard
```

**Netlify (Recommended for static sites):**
```bash
# Drag dist/ folder to netlify.com/drop
# Or connect GitHub repo for auto-deployment
```

**GitHub Pages:**
```bash
# Build and push to gh-pages branch
npm run build
npm run deploy
```

---

## **🎯 Key Advantages**

### **Developer Experience**
- **Familiar Tools**: Markdown, Git, VS Code
- **Live Reload**: Instant feedback loop
- **Version Control**: Track changes, collaborate
- **No Lock-in**: Pure web standards

### **Professional Output**
- **Modern Design**: CSS3, animations, interactions
- **Responsive**: Works on any device
- **Fast Loading**: Optimized static files
- **Accessible**: WCAG compliant by default

### **Flexibility**
- **Custom Components**: Vue.js ecosystem
- **Themes**: Built-in + custom styling
- **Export Formats**: PDF, PNG, SPA, PPTX
- **Hosting**: Any static host works

### **AI Integration**
- **Claude Code Primary**: Content planning and optimization
- **Smart Images**: AI-generated visuals matching content
- **Professional Writing**: Engaging titles and flow
- **Design Intelligence**: Color schemes and layouts

---

## **🚀 Sample Implementation**

### **Darren Hardy Presentation with New Workflow**

**1. Content Planning (Claude Code):**
```
Input: "Darren Hardy success principles, compound effect, personal responsibility"

Output: Complete Slidev markdown with:
- 10 structured slides
- Image prompts for each slide
- Speaker notes
- Theme suggestions
- Transition recommendations
```

**2. Project Setup:**
```bash
npm create slidev@latest darren-hardy-presentation
cd darren-hardy-presentation
npm run dev
```

**3. Live Development:**
- Edit `slides.md` in VS Code
- See changes instantly at `localhost:3030`
- Add AI-generated images to `/public/`
- Customize theme in `style.css`

**4. Stakeholder Review:**
- Share dev server link
- Collect feedback in real-time
- Make live edits during review calls

**5. Production Deploy:**
```bash
npm run build
vercel --prod
```

**Result**: Professional presentation at custom domain, mobile-responsive, fast-loading, version-controlled.

---

## **📊 Comparison: Old vs New Workflow**

| Feature | Old (PowerPoint) | New (Slidev + Claude Code) |
|---------|------------------|----------------------------|
| **Setup Time** | Manual design | 5 minutes automated |
| **Preview** | Static files | Live browser preview |
| **Collaboration** | Email attachments | Live URLs + Git |
| **Customization** | Limited templates | Full CSS/JS control |
| **Images** | Manual sourcing | AI-generated on demand |
| **Version Control** | File copies | Git history |
| **Hosting** | Email/USB | Global CDN |
| **Mobile** | Poor | Responsive by default |
| **Updates** | Rebuild/resend | Instant deployment |
| **Cost** | Software licenses | Free + hosting ($0-10/mo) |

---

## **💡 Best Practices**

### **Content Strategy**
- Start with Claude Code analysis
- Focus on one idea per slide
- Use 6-word bullet rule
- Include speaker notes for flow

### **Visual Design**
- Consistent color scheme throughout
- High-contrast for readability
- Professional typography hierarchy
- Strategic use of whitespace

### **Technical Implementation**
- Keep slides.md organized with comments
- Use semantic HTML in components
- Optimize images (WebP format)
- Test on multiple devices

### **Collaboration**
- Use descriptive commit messages
- Create feature branches for major changes
- Share preview links early and often
- Document theme customizations

---

**This workflow combines the power of AI content creation with modern web development practices, resulting in professional presentations that are fast, flexible, and future-proof.**