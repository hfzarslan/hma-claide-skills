# GitHub Repo Post Writer

Transform GitHub repositories into **educational, value-driven** social media posts that teach and help your audience. Goes beyond just sharing - focuses on explaining concepts, solving problems, and providing learning value.

## What This Skill Does

Takes a GitHub repository URL and generates **educational posts** that feature:
- **Problem Statement**: What problem does this solve?
- **Learning Value**: What will readers learn?
- **Practical Use Cases**: Real-world applications
- **How It Works**: Simplified explanation
- **Key Capabilities**: 3-5 main features
- **Getting Started**: Quick tutorial/tips
- **When to Use**: Best use cases
- **Learning Resources**: Docs, tutorials, examples
- Tech stack and GitHub link
- Educational hashtags

## When to Use This Skill

Use this skill when you:
- Found an interesting GitHub repo and want to share it
- Need to create content for LinkedIn or Facebook
- Want to maintain consistent posting style
- Need professional tech content quickly
- Want to highlight trending tools/frameworks
- Are building your personal brand as an AI engineer

## How It Works

The skill:
1. Fetches the repository from GitHub
2. Analyzes the README, description, and metadata
3. Extracts key features and capabilities
4. Identifies the tech stack
5. Generates an engaging post following best practices
6. Suggests relevant hashtags based on content
7. Recommends visual assets to use

## Post Format (Educational & Value-Driven)

**Teaching-First Approach** - Every post should educate and add value:

```
[🎓 Educational Hook - Problem/Question]

💡 What It Solves:
[The specific problem this tool addresses]

📚 What You'll Learn:
• [Learning point 1]
• [Learning point 2]
• [Learning point 3]

🔧 How It Works:
[Simple 2-3 sentence explanation of the concept/approach]

✨ Key Capabilities:
✅ [Capability 1 - with practical benefit]
✅ [Capability 2 - with practical benefit]
✅ [Capability 3 - with practical benefit]

🚀 Perfect For:
• [Use case 1]
• [Use case 2]
• [Use case 3]

💻 Quick Start:
[1-2 sentence getting started tip or code example]

📖 Learn More: [GitHub Link]
Tech Stack: [Languages/Frameworks]
⭐ [Star count]

#LearnAI #Tutorial #[Topic] [educational hashtags]
```

**Value-First Principles:**
- Lead with the problem/learning opportunity
- Explain concepts, don't just list features
- Provide practical, actionable insights
- Help readers understand WHEN and WHY to use it
- Include learning resources

## Usage Examples

### Example 1: Basic Usage
```
Create a social media post for https://github.com/langchain-ai/langchain
```

### Example 2: Specify Platform
```
Write a LinkedIn post about https://github.com/microsoft/autogen
```

### Example 3: Custom Tone
```
Generate an exciting Facebook post for this RAG framework: https://github.com/run-llama/llama_index
```

### Example 4: Short Form
```
Create a concise post (max 150 words) for https://github.com/gpt-engineer-org/gpt-engineer
```

### Example 5: Technical Audience
```
Write a detailed technical post for AI engineers about https://github.com/crewAIInc/crewAI
```

## Example Output (Educational Format)

**Input:** `https://github.com/langchain-ai/langchain`

**Output:**
```
🎓 Struggling to Build Complex LLM Applications?

💡 What It Solves:
Building production LLM apps requires chaining prompts, managing context,
integrating tools, and handling agent workflows. LangChain simplifies all of this.

📚 What You'll Learn:
• How to chain LLM calls for complex workflows
• Building AI agents that use external tools
• Managing conversation memory and context
• Connecting LLMs to your data sources

🔧 How It Works:
LangChain provides modular "chains" that connect LLMs, prompts, and tools.
Think of it as LEGO blocks for building AI applications - each component
handles one task, and you connect them to build sophisticated systems.

✨ Key Capabilities:
✅ Pre-built chains for common patterns (Q&A, summarization, analysis)
✅ Agent framework - LLMs can decide which tools to use
✅ Memory systems - maintain context across conversations
✅ RAG support - connect LLMs to your documents/databases
✅ 100+ integrations - OpenAI, Anthropic, vector DBs, and more

🚀 Perfect For:
• Building chatbots with domain knowledge
• Document Q&A and analysis systems
• Autonomous agents that use tools
• Production-ready LLM applications

💻 Quick Start:
Install: `pip install langchain`
Create a simple chain in 5 lines to answer questions from your docs!

📖 Learn More: github.com/langchain-ai/langchain
Tech Stack: Python, TypeScript
⭐ 85K+ stars | 📚 Extensive docs & tutorials

#LearnAI #LLM #Tutorial #AgenticAI #Python #AIEngineering
```

**Why This Format Works:**
- ✅ Teaches the concept (what is "chaining"?)
- ✅ Explains the problem it solves
- ✅ Shows practical applications
- ✅ Helps readers understand when to use it
- ✅ Provides actionable next steps
- ✅ Adds real value, not just promotion

---

## POST VARIETY - Multiple Styles Available

The skill can generate posts in **8 different styles** to keep your content fresh and engaging:

### Style 1: Problem-Solution Format (Above Example)
**Best for:** New tools solving specific problems
**Tone:** Helpful, educational
**Length:** 200-250 words

### Style 2: Tutorial/How-To Format
```
📚 Learn: Building AI Agents in 10 Minutes

Ever wanted to build an AI agent but thought it was too complex?
Let me show you how AutoGen makes it simple.

🎯 What We'll Build:
A multi-agent system where AI agents collaborate to solve tasks

Step-by-Step:
1️⃣ Install: pip install pyautogen
2️⃣ Create two agents (assistant + user proxy)
3️⃣ Define their roles and tools
4️⃣ Let them collaborate!

💡 Key Concept:
Agents communicate through natural language - one plans,
another executes. They iterate until the task is complete.

Real Example:
"Analyze this dataset and create visualizations"
→ Agent 1 writes analysis code
→ Agent 2 reviews and suggests improvements
→ Agent 1 implements changes
→ Final output: Clean analysis + charts

🔥 Why This Matters:
Traditional AI = single model doing everything
Agentic AI = specialized agents collaborating (more powerful!)

Try it yourself: [link]

#Tutorial #AgenticAI #LearnByDoing #Python
```

### Style 3: Comparison/Context Format
```
🤔 AutoGen vs CrewAI vs LangGraph - Which Should You Learn?

I spent the weekend testing all three agentic AI frameworks.
Here's what I discovered:

📊 Quick Comparison:

AutoGen (Microsoft)
✅ Best for: Research & experimentation
✅ Strength: Flexible agent conversations
⚠️ Learning curve: Moderate
👉 Use when: Building experimental multi-agent systems

CrewAI
✅ Best for: Production workflows
✅ Strength: Role-based agents (like a team)
⚠️ Learning curve: Easy
👉 Use when: You need agents with specific jobs

LangGraph
✅ Best for: Complex, stateful workflows
✅ Strength: Graph-based control flow
⚠️ Learning curve: Steeper
👉 Use when: You need precise control over agent behavior

💡 My Recommendation:
Starting out? → CrewAI (easiest)
Research project? → AutoGen (most flexible)
Production app? → LangGraph (most control)

What's your experience with these? Drop a comment!

#AgenticAI #Comparison #DevTools
```

### Style 4: Deep-Dive Educational
```
🧠 Understanding RAG: Beyond the Basics

Most people know RAG = "Retrieval-Augmented Generation"
But do you understand WHY it's revolutionary?

Let me break it down:

❌ The Problem with Plain LLMs:
• Training data has a cutoff date
• Can't access your private data
• Hallucinate when unsure
• Expensive to retrain

✅ The RAG Solution:
Instead of training everything into the model,
we RETRIEVE relevant information at query time.

🔧 How It Actually Works:

1. Preparation Phase:
   - Split documents into chunks
   - Convert to embeddings (vector representations)
   - Store in vector database

2. Query Phase:
   - User asks a question
   - Convert question to embedding
   - Find similar chunks (semantic search)
   - Feed chunks + question to LLM
   - LLM generates answer with context

💡 The Magic:
Your LLM now has access to up-to-date, domain-specific
knowledge WITHOUT expensive retraining!

🚀 Real-World Example:
Customer support bot:
- Retrieves from your knowledge base
- Answers based on YOUR documentation
- Updates instantly when docs change
- No retraining needed!

📚 Want to implement RAG?
LlamaIndex makes it simple: [link]

What are you building with RAG? Share below!

#RAG #DeepDive #AIEducation #LearningAI
```

### Style 5: Personal Story/Experience
```
💭 I Just Built My First AI Agent - Here's What I Learned

Two weeks ago, I had never touched agentic AI.
Today, I have a working multi-agent system.

Here's my journey (and what you should know):

Week 1: The Confusion Phase 😵
• Tried to learn everything at once
• Overwhelmed by options
• Tutorial hell (watched, didn't build)

The Turning Point:
Found CrewAI - simpler than I expected

Week 2: Building & Learning 🚀
• Started with a simple use case
• Built a research assistant (2 agents)
• Agent 1: Searches for information
• Agent 2: Summarizes findings

💡 3 Key Lessons:

1. Start Small
   Don't build a 10-agent system first.
   Start with 2 agents, one simple task.

2. Think in Roles
   Each agent should have ONE clear job.
   Like a team: researcher, writer, reviewer.

3. Test Iteratively
   Agents won't be perfect first try.
   Refine prompts based on results.

🔧 My Current Stack:
• CrewAI for agent orchestration
• GPT-4 for reasoning
• Serper API for web search

⏱️ Time Investment:
• Learning basics: 3 hours
• First working prototype: 2 hours
• Refinement: ongoing

🎯 Next Steps:
Adding memory so agents remember past interactions.

If I can do this in 2 weeks, so can you!

Resources: [link]

#MyJourney #AgenticAI #Learning #BuildInPublic
```

### Style 6: Quick Tip/Hack Format
```
⚡ Quick Tip: Speed Up Your RAG System 10x

Slow retrieval killing your RAG performance?

Here's a simple trick I learned:

❌ What most people do:
Search ALL documents every time
→ Slow for large databases

✅ What you should do:
Add metadata filters BEFORE vector search

Example:
{
  "filters": {
    "date": "2024",
    "category": "technical",
    "language": "en"
  }
}

Result: Search only relevant subset
⚡ 10x faster queries
💰 Lower compute costs
✨ More accurate results

Implementation:
LlamaIndex & LangChain both support this!

Code example: [link]

Try it today and see the difference!

#QuickTip #RAG #Performance #DevTips
```

### Style 7: Myth-Busting Format
```
🚫 Stop Believing These RAG Myths!

I see these misconceptions everywhere.
Let's set the record straight:

MYTH #1: "RAG is just fancy search + LLM"
REALITY: ❌
RAG involves semantic understanding, not keyword matching.
Embeddings capture MEANING, not just words.

MYTH #2: "RAG eliminates all hallucinations"
REALITY: ❌
RAG REDUCES hallucinations significantly, but doesn't eliminate them.
LLM can still misinterpret retrieved context.

MYTH #3: "You need a huge dataset for RAG"
REALITY: ❌
RAG works even with small, focused datasets!
Quality > Quantity for domain-specific knowledge.

MYTH #4: "RAG is expensive to run"
REALITY: ✅ (sort of)
Initial setup has costs, but cheaper than continuous retraining!
Plus, you only retrieve what you need.

MYTH #5: "RAG is too complex for beginners"
REALITY: ❌
Tools like LlamaIndex make it accessible!
You can build a basic RAG system in < 50 lines of code.

💡 The Truth:
RAG is powerful but not magic.
Understand its strengths AND limitations.

Want to learn RAG the right way?
Check out: [link]

What other myths should I bust? Comment below!

#MythBusting #RAG #AIEducation #FactCheck
```

### Style 8: News/Announcement + Analysis
```
🔥 CrewAI Just Released v0.11 - Game Changer!

Just tested the new release. Here's why you should care:

🆕 What's New:
• Sequential task execution (finally!)
• Built-in memory across agents
• Custom tool creation simplified
• Better error handling

🎯 Why This Matters:

Before:
Agents executed in parallel → chaos when order matters

After:
Define task sequence → agents work in order
Perfect for: research → write → review workflows

📊 Real Impact:
I rebuilt my content research agent:
• 40% more reliable outputs
• Better quality (sequential review)
• Easier to debug

💻 Migration:
Upgrading is smooth - backward compatible!
New features are opt-in.

Example code:
```python
from crewai import Crew, Task

tasks = [research_task, write_task, review_task]
crew = Crew(tasks=tasks, sequential=True)  # ← new!
```

🚀 Who Should Upgrade:
✅ Using workflows with dependencies
✅ Building production agents
✅ Need better reliability

⏳ Who Can Wait:
→ Simple parallel workflows
→ Still experimenting

Full changelog: [link]

Upgrading today - will share results!

#CrewAI #Update #AgenticAI #DevUpdate
```

---

## Choosing the Right Style

**Use Style 1 (Problem-Solution)** when:
- Introducing new tools
- Audience is beginners
- Tool solves a clear pain point

**Use Style 2 (Tutorial)** when:
- Teaching a specific skill
- Have a clear step-by-step process
- Want high engagement

**Use Style 3 (Comparison)** when:
- Multiple tools in same category
- Helping audience choose
- You have personal experience with all

**Use Style 4 (Deep-Dive)** when:
- Explaining complex concepts
- Audience is technical
- Want to establish expertise

**Use Style 5 (Personal Story)** when:
- Sharing your journey
- Building relatability
- Encouraging others to start

**Use Style 6 (Quick Tip)** when:
- Short, actionable insight
- Busy audience
- Want quick engagement

**Use Style 7 (Myth-Busting)** when:
- Common misconceptions exist
- Want to educate market
- Establish thought leadership

**Use Style 8 (News + Analysis)** when:
- Major releases/updates
- Time-sensitive content
- Adding unique perspective

---

## Requesting Specific Styles

You can request any style:

```
"Create a tutorial-style post for [repo]"
"Write a comparison post between X, Y, and Z"
"Generate a personal story post about learning [tool]"
"Create a quick tip post for optimizing [feature]"
"Write a myth-busting post about [concept]"
```

The skill will adapt the content to match the requested style!
✅ Production-ready with extensive docs

Tech Stack: Python, TypeScript

⭐ 85K+ stars | 🔗 github.com/langchain-ai/langchain

Perfect for building chatbots, Q&A systems, document analysis, and autonomous agents!

#GenerativeAI #LLM #AgenticAI #AIEngineering #LangChain #Python #AITools
```

## Customization Options

You can request:
- **Platform-specific**: LinkedIn (professional), Facebook (casual)
- **Length**: Short (100 words), Medium (150 words), Long (200+ words)
- **Tone**: Professional, Enthusiastic, Technical, Educational
- **Audience**: Developers, Business leaders, AI enthusiasts, Beginners
- **Focus**: Features, Use cases, Tech stack, Performance

## Smart Features

**Hashtag Intelligence:**
- Analyzes repo topics and README
- Suggests trending hashtags in AI/tech
- Balances broad (#AI) and specific (#AgenticAI) tags
- Limits to 5-8 hashtags for optimal engagement

**Visual Recommendations:**
- Screenshot suggestions (README, architecture diagram)
- Repo stats graphic (stars, forks, contributors)
- Logo/icon if available
- Code snippet highlights

**Engagement Optimization:**
- Attention-grabbing hooks
- Clear value propositions
- Scannable bullet points
- Actionable CTAs (call-to-action)

## Post Variations

The skill can generate multiple versions:

**Version 1: Feature-Focused**
```
Highlights what the tool does
Lists key capabilities
Technical details
```

**Version 2: Use-Case Focused**
```
Shows practical applications
Real-world examples
Benefits for users
```

**Version 3: Comparison/Context**
```
Positions vs alternatives
Market context
When to use it
```

## Platform-Specific Optimization

**LinkedIn Posts:**
- Professional tone
- Industry insights
- Technical depth
- Hashtags: 5-7 professional tags
- Length: 150-200 words

**Facebook Posts:**
- Conversational tone
- Broader appeal
- Visual emphasis
- Hashtags: 3-5 trending tags
- Length: 100-150 words

**Twitter/X Threads:**
- Concise, punchy
- Thread format (multiple tweets)
- Emoji emphasis
- Hashtags: 2-3 focused tags

## Integration with Other Skills

Works seamlessly with:
- **GitHub Repo Finder**: Find repos → Generate posts
- **Content Scheduler**: Schedule generated posts
- **Visual Content Generator**: Create accompanying graphics

## Quality Checks

The skill ensures:
- ✅ Accurate information from official README
- ✅ Current star counts and stats
- ✅ Valid GitHub URLs
- ✅ Appropriate hashtags
- ✅ No exaggerated claims
- ✅ Proper attribution
- ✅ Platform-appropriate length

## Advanced Usage

**Multi-Repo Comparison:**
```
Create a comparison post between these 3 agentic AI frameworks:
- https://github.com/microsoft/autogen
- https://github.com/crewAIInc/crewAI
- https://github.com/langchain-ai/langgraph
```

**Series Posts:**
```
Generate a 3-part post series about https://github.com/run-llama/llama_index
covering: 1) Overview, 2) Key Features, 3) Getting Started
```

**Announcement Style:**
```
Create a "just discovered this" style post for https://github.com/BerriAI/litellm
```

## Tips for Maximum Engagement

1. **Post Timing**: Use with Content Scheduler for optimal times
2. **Visuals**: Always include a screenshot or graphic
3. **Authenticity**: Add your personal experience if you've used it
4. **Questions**: End with a question to drive comments
5. **Updates**: Mention if it's newly trending or recently updated
6. **Value**: Focus on "what problem it solves" not just "what it is"

## Behind the Scenes

The skill:
- Uses WebFetch to read GitHub README
- Extracts metadata via GitHub API simulation
- Analyzes content with AI for key features
- Applies proven copywriting frameworks
- Formats according to platform best practices
- Validates hashtags against trending topics

## Content Safety

- Verifies repository exists and is public
- Checks for appropriate/professional content
- Avoids controversial topics
- Ensures accurate representation
- Respects open-source licenses and attribution

## Iteration Support

If you need adjustments:
```
"Make it more technical"
"Shorten to 100 words"
"Add more emojis"
"Focus on the RAG capabilities"
"Make it sound more exciting"
```

The skill will regenerate with your feedback!
