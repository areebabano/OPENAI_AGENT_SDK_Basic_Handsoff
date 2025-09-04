# 🔀 Handoffs in OpenAI Agent SDK

## 📌 What Are Handoffs?
In the **latest OpenAI Agent SDK**, **handoffs** are a way for one agent to delegate tasks to another specialized agent while the **orchestrator (main agent)** retains overall control.  

Think of it like a **project manager (orchestrator)** assigning specific tasks to **specialist team members (handoff agents)**.  
The manager decides *when and which* agent should handle a query, but never loses control.

---

## 📌 Types of Handoffs
1. **Direct Handoff (Simple)**  
   - Add an agent directly to the `handoffs` list.  
   - The agent uses only its original instructions.  
   - Ideal for straightforward tasks with no extra customization.  
   - Example:  
     ```python
     handoffs=[billing_agent]
     ```

2. **Wrapped Handoff (Customized)**  
   - Use `handoff(agent, instructions="...")` to wrap the agent.  
   - Lets you add **extra instructions, rename the role, or adjust behavior** while keeping the original instructions.  
   - Example:  
     ```python
     handoffs=[handoff(refunds_agent, instructions="Ask for Order ID politely before processing.")]
     ```

---

## 📌 Why Use Handoffs?
- ✅ **Separation of Concerns** – Each agent handles its area of expertise.  
- ✅ **Reusability** – Same agent can be reused in different contexts.  
- ✅ **Customization** – Add extra instructions dynamically without modifying the original agent.  
- ✅ **Control** – Orchestrator agent decides which handoff agent to trigger.

---

## 📌 Example Scenarios

### 1. Customer Support Bot
- `billing_agent` → direct handoff (handles billing queries).  
- `handoff(refunds_agent, instructions="Greet politely and request Order ID.")` → refund queries with extra instructions.

### 2. Education Assistant
- `math_agent` → direct handoff (solves math problems).  
- `handoff(english_agent, instructions="Correct grammar only, ignore translations.")` → restricted English role.

### 3. Multi-Language Translator
- `handoff(translation_agent, instructions="Translate English → Urdu")`  
- `handoff(translation_agent, instructions="Translate English → French")`  

One agent reused with different instructions for multiple roles.

---

## 📌 Key Takeaways
- `handoffs=[agent]` → direct usage with original instructions.  
- `handoffs=[handoff(agent, instructions="...")]` → agent with merged/custom instructions.  
- Extra instructions are **combined with the agent’s original instructions**.  
- Orchestrator always **retains control**.  
- Makes your system **modular, flexible, and reusable**.

---

## 📌 Flow Diagram

```
User Query
     │
     ▼
Orchestrator / Principle Agent
     │
     └─► Handoff Agent (math_agent / english_agent)
              └─ Generates response (final_output)
     │
     ▼
final_output = Handoff Agent's response
```