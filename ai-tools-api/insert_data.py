from app.database.db import SessionLocal
from app.models.ai_tool_model import AITool

db = SessionLocal()


tools = [

    {
        "name": "ChatGPT",
        "category": "AI Chatbots & General AI",
        "website": "https://chatgpt.com",
        "pricing": "Freemium",
        "description": "AI chatbot and assistant"
    },

    {
        "name": "Claude",
        "category": "AI Chatbots & General AI",
        "website": "https://claude.ai",
        "pricing": "Freemium",
        "description": "Reasoning AI assistant"
    },

    {
        "name": "Gemini",
        "category": "AI Chatbots & General AI",
        "website": "https://gemini.google.com",
        "pricing": "Freemium",
        "description": "Google AI assistant"
    },

    {
        "name": "Perplexity AI",
        "category": "AI Chatbots & General AI",
        "website": "https://www.perplexity.ai",
        "pricing": "Freemium",
        "description": "AI search assistant"
    },

    {
        "name": "DeepSeek",
        "category": "AI Chatbots & General AI",
        "website": "https://www.deepseek.com",
        "pricing": "Free",
        "description": "Open AI reasoning model"
    },

    {
        "name": "GitHub Copilot",
        "category": "AI Coding Tools",
        "website": "https://github.com/features/copilot",
        "pricing": "Freemium",
        "description": "AI coding assistant"
    },

    {
        "name": "Cursor",
        "category": "AI Coding Tools",
        "website": "https://cursor.com",
        "pricing": "Freemium",
        "description": "AI code editor"
    },

    {
        "name": "Windsurf",
        "category": "AI Coding Tools",
        "website": "https://windsurf.com",
        "pricing": "Freemium",
        "description": "AI programming IDE"
    },

    {
        "name": "Codeium",
        "category": "AI Coding Tools",
        "website": "https://codeium.com",
        "pricing": "Freemium",
        "description": "AI autocomplete coding tool"
    },

    {
        "name": "Replit AI",
        "category": "AI Coding Tools",
        "website": "https://replit.com",
        "pricing": "Freemium",
        "description": "AI cloud coding assistant"
    },

    {
        "name": "Blackbox AI",
        "category": "AI Coding Tools",
        "website": "https://www.blackbox.ai",
        "pricing": "Freemium",
        "description": "AI developer assistant"
    },

    {
        "name": "Tabnine",
        "category": "AI Coding Tools",
        "website": "https://www.tabnine.com",
        "pricing": "Freemium",
        "description": "AI code completion"
    },

    {
        "name": "Amazon CodeWhisperer",
        "category": "AI Coding Tools",
        "website": "https://aws.amazon.com/codewhisperer",
        "pricing": "Freemium",
        "description": "AWS AI coding tool"
    },

    {
        "name": "V0",
        "category": "AI Coding Tools",
        "website": "https://v0.dev",
        "pricing": "Freemium",
        "description": "AI UI generator"
    },

    {
        "name": "Bolt.new",
        "category": "AI Coding Tools",
        "website": "https://bolt.new",
        "pricing": "Freemium",
        "description": "AI full stack builder"
    },

    {
        "name": "Lovable",
        "category": "AI Coding Tools",
        "website": "https://lovable.dev",
        "pricing": "Freemium",
        "description": "AI app builder"
    },

    {
        "name": "Midjourney",
        "category": "AI Image Generation Tools",
        "website": "https://www.midjourney.com",
        "pricing": "Paid",
        "description": "AI image generation"
    },

    {
        "name": "DALL-E",
        "category": "AI Image Generation Tools",
        "website": "https://openai.com/dall-e",
        "pricing": "Freemium",
        "description": "OpenAI image generator"
    },

    {
        "name": "Stable Diffusion",
        "category": "AI Image Generation Tools",
        "website": "https://stability.ai",
        "pricing": "Free",
        "description": "Open source image generation"
    },

    {
        "name": "Leonardo AI",
        "category": "AI Image Generation Tools",
        "website": "https://leonardo.ai",
        "pricing": "Freemium",
        "description": "Creative AI image generation"
    },

    {
        "name": "Runway ML",
        "category": "AI Video Generation Tools",
        "website": "https://runwayml.com",
        "pricing": "Freemium",
        "description": "AI video editing platform"
    },

    {
        "name": "Sora",
        "category": "AI Video Generation Tools",
        "website": "https://openai.com/sora",
        "pricing": "Paid",
        "description": "AI video generation model"
    },

    {
        "name": "ElevenLabs",
        "category": "AI Voice & Music Tools",
        "website": "https://elevenlabs.io",
        "pricing": "Freemium",
        "description": "AI voice generation"
    },

    {
        "name": "Suno AI",
        "category": "AI Voice & Music Tools",
        "website": "https://suno.com",
        "pricing": "Freemium",
        "description": "AI music generation"
    },

    {
        "name": "Jasper AI",
        "category": "AI Writing & Content Tools",
        "website": "https://www.jasper.ai",
        "pricing": "Paid",
        "description": "AI content writer"
    },

    {
        "name": "Copy.ai",
        "category": "AI Writing & Content Tools",
        "website": "https://www.copy.ai",
        "pricing": "Freemium",
        "description": "AI copywriting assistant"
    },

    {
        "name": "Gamma",
        "category": "AI Presentation Tools",
        "website": "https://gamma.app",
        "pricing": "Freemium",
        "description": "AI presentation builder"
    },

    {
        "name": "Figma AI",
        "category": "AI Design & UI/UX Tools",
        "website": "https://www.figma.com/ai",
        "pricing": "Freemium",
        "description": "AI design assistant"
    },

    {
        "name": "Otter AI",
        "category": "AI Productivity Tools",
        "website": "https://otter.ai",
        "pricing": "Freemium",
        "description": "AI meeting transcription"
    },

    {
        "name": "Zapier AI",
        "category": "AI Automation & Agents",
        "website": "https://zapier.com/ai",
        "pricing": "Freemium",
        "description": "AI workflow automation"
    },

    {
        "name": "LangChain",
        "category": "AI Automation & Agents",
        "website": "https://www.langchain.com",
        "pricing": "Freemium",
        "description": "LLM application framework"
    },

    {
        "name": "Consensus",
        "category": "AI Research & Study Tools",
        "website": "https://consensus.app",
        "pricing": "Freemium",
        "description": "AI academic search engine"
    },

    {
        "name": "Remini AI",
        "category": "AI Photo Enhancement Tools",
        "website": "https://remini.ai",
        "pricing": "Freemium",
        "description": "AI photo enhancement"
    },

    {
        "name": "Llama",
        "category": "Open Source AI Models",
        "website": "https://ai.meta.com/llama",
        "pricing": "Free",
        "description": "Meta open source LLM"
    },

    {
        "name": "Hugging Face",
        "category": "AI APIs & Infrastructure",
        "website": "https://huggingface.co",
        "pricing": "Freemium",
        "description": "AI model hosting platform"
    },

    {
        "name": "AdCreative AI",
        "category": "AI Marketing Tools",
        "website": "https://www.adcreative.ai",
        "pricing": "Freemium",
        "description": "AI marketing creatives"
    },

    {
        "name": "Kickresume AI",
        "category": "AI Resume & Career Tools",
        "website": "https://www.kickresume.com",
        "pricing": "Freemium",
        "description": "AI resume builder"
    },

    {
        "name": "Khanmigo",
        "category": "AI Education Tools",
        "website": "https://www.khanacademy.org/khan-labs",
        "pricing": "Free",
        "description": "AI tutor assistant"
    },

    {
        "name": "Glass Health",
        "category": "AI Healthcare Tools",
        "website": "https://glass.health",
        "pricing": "Freemium",
        "description": "AI healthcare assistant"
    },

    {
        "name": "Harvey AI",
        "category": "AI Legal Tools",
        "website": "https://www.harvey.ai",
        "pricing": "Paid",
        "description": "AI legal assistant"
    },

    {
        "name": "AlphaSense",
        "category": "AI Finance Tools",
        "website": "https://www.alpha-sense.com",
        "pricing": "Paid",
        "description": "AI finance intelligence"
    },

    {
        "name": "Scenario AI",
        "category": "AI 3D & Gaming Tools",
        "website": "https://www.scenario.com",
        "pricing": "Freemium",
        "description": "AI gaming assets"
    },

    {
        "name": "DeepL AI",
        "category": "AI Translation Tools",
        "website": "https://www.deepl.com",
        "pricing": "Freemium",
        "description": "AI translation service"
    },

    {
        "name": "You.com",
        "category": "AI Search Engines",
        "website": "https://you.com",
        "pricing": "Freemium",
        "description": "AI search engine"
    }

]


## DATA BASE ENTER 

for tool in tools:

    exists = db.query(AITool).filter(
        AITool.name == tool["name"]
    ).first()

    if not exists:

        new_tool = AITool(
            name=tool["name"],
            category=tool["category"],
            website=tool["website"],
            pricing=tool["pricing"],
            description=tool["description"]
        )

        db.add(new_tool)

db.commit()

print("Data inserted successfully 😄")