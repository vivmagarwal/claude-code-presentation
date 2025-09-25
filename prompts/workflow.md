# 🚀 Production-Ready Presentation Workflow

## Intelligent LLM-First Process

This system leverages Claude Code's intelligence instead of rigid scripts. Every step is contextually aware and adaptive.

## Step 1: Human Planning
**File**: `planning/presentation-plan.yml`
**Who**: Content creator, business user, presenter
**What**: Human-friendly planning in plain English with clear explanations

## Step 2: LLM Intelligence Processing
**Tool**: Claude Code Task Agent
**Process**:
1. Read human planning file
2. Apply professional guidelines intelligently
3. Make contextual design decisions
4. Generate professional slides.md
5. Create intelligent image prompts
6. Provide quality report and next steps

## Step 3: Live Preview & Iteration
**Tool**: Slidev development server
**Process**: Real-time editing with hot module reload
**URL**: http://localhost:3030

## Step 4: Image Generation (If Needed)
**Tool**: Claude Code + AI image generation
**Process**: Use contextual prompts to generate professional visuals

## Step 5: Review & Collaboration
**Tool**: Human review + LLM feedback processing
**Process**: Iterative improvement based on stakeholder input

## Production Commands

```bash
# Start development (live preview)
npm run dev

# Generate images with Claude Code (if needed)
# Images are generated contextually when requested

# Build for production deployment
npm run build

# Export to PDF/PNG for offline use
npm run export
```

## Quality Assurance

The LLM ensures:
- **Professional design standards**
- **Accessibility compliance**
- **Brand consistency**
- **Content optimization**
- **Technical correctness**
- **Responsive layouts**

## Deployment Options

- **Vercel/Netlify**: Drag `dist/` folder or connect GitHub repo
- **GitHub Pages**: Automatic deployment from main branch
- **Custom hosting**: Upload static files anywhere
- **PDF export**: For traditional distribution

This workflow is **intelligence-first**, **context-aware**, and **production-ready** for enterprise use.