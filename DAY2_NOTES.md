# Day 2 - Local Kannada Model

## Runtime

- llama.cpp
- Build: b13793
- Hardware: Intel Core i5-1240P
- Inference: CPU

## Models Tested

### 1. Qwen3 1.7B

- Quantization: Q4_K_M
- Format: GGUF
- Size: 1.28 GB
- Kannada quality: Poor
- Decision: Rejected for MVP

### 2. Dhīr 2B

- Quantization: Q4_K_M
- Format: GGUF
- Size: 1.19 GB
- Kannada generation: Good
- Science accuracy: Needs textbook grounding
- Best observed generation speed: 13.7 tokens/sec
- Decision: Leading MVP candidate

## Science Testing

- Tested water cycle explanation.
- Initial answer contained scientific errors.
- More detailed prompt improved the answer.
- Short answer was mostly acceptable.

## Day 2 Result

Successfully installed llama.cpp and tested
local Kannada generation using Dhīr 2B.

## Next Step

Build textbook PDF extraction and RAG.
