# CHUNKING

> Exploring different types of chunking Used in Retrivel 

## Table of Contents 

[Why?]



Why 

Information Overload if not bounded - ex: Attention Span 

Architectural inductive bias (aka inherent structural bias)

Structured Memory - Compression and prioritization - ex:  summarization, or hierarchical representations (i.e. chapter, page, paragraph, sentence etc ) 


| Architecture           | Flow                           | Best For                      | Example Industry Use           | Real Products                   |
| ---------------------- | ------------------------------ | ----------------------------- | ------------------------------ | ------------------------------- |
| **RAG Before LLM**     | Query → RAG → LLM              | Clear Q&A, support            | E-commerce FAQs, HR bots       | ChatGPT KB, Perplexity          |
| **LLM Before RAG**     | Query → LLM refine → RAG → LLM | Vague queries, natural search | Legal research, medical lookup | Bing Copilot, Harvey AI         |
| **Hybrid (LLM ↔ RAG)** | Query ↔ RAG loop ↔ LLM         | Complex reasoning, synthesis  | Finance, enterprise copilots   | Microsoft Copilot, BloombergGPT |
