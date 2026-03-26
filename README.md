# Competence Analysis: Evaluating Open Source AI Models

## Research Plan

In this task, I explored open source AI models, focusing on GPT-J, to assess student competence in Python programming within the context of the open source [workshop_booking](https://github.com/FOSSEE/workshop_booking) project. GPT-J was selected for its open availability, strong language and code understanding, and active community support.

The evaluation involved applying GPT-J to sample student Python submissions to generate prompts assessing conceptual knowledge, identifying misconceptions, and encourage deeper reflection without giving away direct solutions. Effectiveness was measured through expert review and semantic similarity analysis.

## Reasoning (Required)

###  What makes a model suitable for high-level competence analysis?

A suitable model deeply understands programming concepts and natural language, supports explainability, and generates prompts fostering critical thinking rather than direct answers.It should go beyond simple syntax checking and analyze code for conceptual understanding, detecting misconceptions or gaps in student reasoning. The model should generate prompts that encourage critical thinking and exploration rather than giving away direct answers. Explainability is also important so educators can trust the model’s outputs and use them effectively as teaching aids.

###  How would you test whether a model generates meaningful prompts?

To test prompt quality, I would combine human expert review with automated evaluations. Educators would assess if the generated prompts are clear, relevant, and help uncover students’ understanding or misconceptions. Automated methods like semantic similarity analysis can be used to compare prompts against known good questions to verify coverage of key topics. Testing on a diverse set of real student code samples ensures practical reliability.

### What trade-offs might exist between accuracy, interpretability, and cost?

Generally, models with higher accuracy require more computational power and become less transparent, which can reduce educator trust. Simpler models are easier and cheaper to run but might miss deeper insights into student thinking. Balancing these trade-offs is essential for deploying solutions that are effective, understandable, and affordable within educational settings.
Balancing accuracy with interpretability and cost is key: accurate models may be resource-intensive and less transparent, while simpler models may lack insight depth.

### Why did you choose the model you evaluated, and what are its strengths or limitations?

I chose GPT-J because it is open source, has strong capabilities in understanding both code and natural language, and benefits from an active developer community. GPT-J can generate detailed, context-aware prompts that are useful for assessing student competence. However, it requires significant computational resources, sometimes produces verbose or off-topic answers, and may need fine-tuning to best suit specific educational goals. Despite these limitations, its flexibility and performance make it a strong candidate for this task.

## Submission Contents

- Model evaluation scripts and data are located in the `model_evaluation/` directory.  
- Setup and usage instructions are included within the project.  
- This project also includes UI/UX enhancements made to the [workshop_booking](https://github.com/FOSSEE/workshop_booking) repository.
- The full project repository is publicly hosted at:  
  [https://github.com/Adarsh0414](https://github.com/Adarsh0414)

---

**Thank you for your consideration and review of this work. I look forward to your valuable feedback.**

---
