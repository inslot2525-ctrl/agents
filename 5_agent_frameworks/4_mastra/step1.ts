/**
 * Step 1: Create the agent.
 *
 * In Mastra an agent is an Agent: a name, instructions (its system prompt), and a
 * model. The model is the routing string "google/gemini-flash-lite-latest", resolved through the
 * Vercel AI SDK, which picks Google and reads GOOGLE_GENERATIVE_AI_API_KEY (env.ts copies GEMINI_API_KEY there).
 * Nothing runs yet; we just build it. Run it with: npm run step1
 */

import "./env.ts";
import { Agent } from "@mastra/core/agent";

const agent = new Agent({
  id: "assistant",
  name: "Assistant",
  instructions: "You are a concise, friendly assistant. Reply in a single short sentence.",
  model: "google/gemini-flash-lite-latest",
});

console.log(`Created agent: ${agent.name}`);
