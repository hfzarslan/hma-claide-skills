# GitHub Repo Finder

Discover trending GitHub repositories for AI, Agentic AI, Generative AI, and Security. This skill helps you find the hottest repos based on stars, topics, recent activity, and more.

## What This Skill Does

- Searches GitHub for trending repositories
- Filters by topics (agentic-ai, generative-ai, rag, llm, ai-agents, security)
- Sorts by stars, recent activity, or creation date
- Provides detailed repo information including:
  - Repository name and description
  - Star count and fork count
  - Primary language and tech stack
  - Last update date
  - GitHub URL
  - Why it's trending

## When to Use This Skill

Use this skill when you need to:
- Find trending AI/ML repositories from the last week/month
- Discover new agentic AI frameworks and tools
- Search for specific topics (RAG, LLM, AI agents, etc.)
- Monitor popular repositories in your domain
- Research what's hot in the AI/ML community
- Find content ideas for social media posts

## How It Works

The skill uses GitHub's search API and web search to:
1. Search repositories by topics, stars, and date ranges
2. Filter results by programming language
3. Sort by relevance, stars, or recent updates
4. Extract key information from README files
5. Analyze why repositories are trending

## Usage Examples

### Example 1: Find Trending Agentic AI Repos
```
Find trending agentic AI repositories from the last week with at least 100 stars
```

### Example 2: Discover RAG Systems
```
Search for GitHub repos about RAG (Retrieval-Augmented Generation) created in the last month
```

### Example 3: Find AI Tools
```
Show me the most starred AI development tools repositories from this year
```

### Example 4: Topic-Specific Search
```
Find trending LLM agent frameworks written in Python
```

### Example 5: Security Tools
```
Discover popular AI-powered security tools on GitHub from the last 3 months
```

## Search Parameters You Can Use

- **Topics**: agentic-ai, generative-ai, rag, llm, ai-agents, langchain, autogen, crewai, llm-agents, ai-security
- **Time Range**: last week, last month, last 3 months, this year
- **Min Stars**: any number (e.g., 100+, 500+, 1000+)
- **Languages**: Python, TypeScript, JavaScript, Go, Rust, etc.
- **Sort By**: stars, recent activity, relevance

## Output Format

For each repository found, you'll get:

```
Repository: [Name]
Description: [Brief description]
⭐ Stars: [count] | 🍴 Forks: [count]
Language: [Primary language]
Last Updated: [date]
URL: https://github.com/[owner]/[repo]

Key Features:
- [Feature 1]
- [Feature 2]
- [Feature 3]

Why Trending: [Brief explanation]
```

## Tips for Best Results

1. **Be Specific**: Mention exact topics (e.g., "agentic AI" vs just "AI")
2. **Set Time Ranges**: Recent repos get more engagement
3. **Filter by Stars**: Popular repos (100+ stars) are usually quality
4. **Combine Criteria**: "Python RAG frameworks from last month with 200+ stars"
5. **Use Exact Topic Names**: Use GitHub's topic format (lowercase, hyphens)

## Integration with Other Skills

This skill works great with:
- **GitHub Repo Post Writer**: Turn found repos into social media posts
- **AI News Aggregator**: Cross-reference with trending papers
- **Content Scheduler**: Plan posts around trending repos

## Behind the Scenes

The skill leverages:
- GitHub Search API for repository discovery
- WebSearch for trending analysis
- README parsing for feature extraction
- Topic and language filtering
- Star/fork/activity metrics analysis

## Common Search Queries

**For AI Engineers:**
- "trending agentic AI frameworks"
- "popular LLM agent libraries"
- "new RAG implementations"

**For Content Creators:**
- "viral AI tools this week"
- "top starred generative AI projects"
- "trending AI repos for LinkedIn posts"

**For Researchers:**
- "latest research implementations"
- "popular transformer models"
- "trending NLP libraries"

## Advanced Filters

You can combine multiple criteria:
```
Find Python-based agentic AI frameworks created in the last 2 months
with at least 500 stars that are actively maintained (updated this week)
```

The skill will handle complex queries and return the most relevant results!
