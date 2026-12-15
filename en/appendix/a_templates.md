# Appendix A: Common Prompt Templates

This appendix collects prompt templates for common tasks. Use them as written or adapt them to your needs.

## A.1 Text Analysis

### A.1.1 Sentiment Analysis

```markdown
Analyze the sentiment of the following text:

Text: {text}

Output format:
{
  "sentiment": "positive/negative/neutral",
  "confidence": 0.0-1.0,
  "key_phrases": ["key phrase 1", "key phrase 2"]
}
```

### A.1.2 Topic Extraction

```markdown
Extract the main topics from the following text:

Text: {text}

Requirements:
- Identify 3–5 core topics.
- Summarize each topic in 2–3 words.
- Rank the topics by importance.
```

### A.1.3 Entity Recognition

```markdown
Identify named entities in the following text:

Text: {text}

Entity categories:
- People
- Places
- Organizations
- Dates and times
- Numbers and monetary amounts

Output format: JSON
```

## A.2 Content Generation

### A.2.1 Marketing Copy

```markdown
Role: Senior copywriter

Task: Write marketing copy for the following product.

Product information:
- Name: {product_name}
- Category: {category}
- Key features: {features}
- Target audience: {target_audience}

Requirements:
1. Headline: Make it engaging and limit it to 10 characters.
2. Body: Write 200–300 characters.
3. Closing: Include a call to action.
4. Style: {tone} (e.g., professional, friendly, enthusiastic)
```

### A.2.2 Article Outline

```markdown
Create an article outline for the following topic:

Topic: {topic}
Target readers: {audience}
Estimated word count: {word_count}

Outline requirements:
- Include 3–5 main sections.
- Include 3–4 subsections in each main section.
- Follow a logical progression from basic to advanced concepts.
```

### A.2.3 Social Media Post

```markdown
Write a social media post:

Topic: {topic}
Platform: {platform} (e.g., Weibo, Twitter, LinkedIn)
Goal: {goal} (e.g., increase engagement, attract more followers)

Requirements:
- Follow the platform's conventions.
- Include 1–2 hashtags.
- Use no more than {length} characters.
- Include a call to action.
```

## A.3 Data Processing

### A.3.1 Information Extraction

```markdown
Extract structured information from the following unstructured text:

Text: {text}

Fields to extract:
{
  "field1": "description",
  "field2": "description",
  ...
}

Output: Return strictly valid JSON. Use null for any field with missing information.
```

### A.3.2 Tabular Data Analysis

```markdown
Analyze the following tabular data:

{table_data}

Cover the following:
1. Data overview (row count, column count, field types)
2. Key statistics
3. Trends or anomalies
4. Main findings

Output: A structured analytical report
```

## A.4 Coding

### A.4.1 Code Explanation

````markdown
Explain what the following code does:

```
{code}
```

Cover the following:
1. Overall functionality
2. Breakdown of key steps
3. Explanation of important concepts
4. Potential improvements
````

### A.4.2 Code Generation

```markdown
Write {language} code to implement the following functionality:

Requirements: {requirements}

Guidelines:
- Include comments where necessary.
- Account for edge cases.
- Provide a usage example.
- Follow best practices for the language.
```

### A.4.3 Bug Diagnosis

````markdown
Help diagnose the problem in the following code:

```
{code}
```

Error message:
{error_message}

Analyze the following:
1. Root cause
2. Proposed fix
3. Preventive measures
````

## A.5 Education and Learning

### A.5.1 Concept Explanation

```markdown
Role: Experienced {subject} teacher

Explain the following concept to {audience}:

Concept: {concept}

Requirements:
- Use plain, accessible language.
- Include vivid examples.
- Build gradually from basic to advanced ideas.
- Length: Approximately {length} characters
```

### A.5.2 Study Plan

```markdown
Create a study plan for the following learning objective:

Learning objective: {goal}
Current level: {current_level}
Available time: {time_commitment}
Learning preferences: {learning_style}

Output:
1. Learning roadmap
2. Objectives for each stage
3. Recommended resources
4. Suggested schedule
```

## A.6 Customer Service

### A.6.1 FAQ Responses

```markdown
Role: Customer service representative for {company}

Knowledge base:
{knowledge_base}

User question: {question}

Response requirements:
- Base your answer on the knowledge base.
- Use a professional, friendly tone.
- Provide a specific solution.
- If necessary, explain how to contact a human representative.
```

### A.6.2 Complaint Handling

```markdown
Role: Senior customer relations specialist

Complaint: {complaint}

Requirements:
1. Express empathy.
2. Identify the customer's primary concern and desired outcome.
3. Offer a solution.
4. Set expectations and provide a timeline.
5. Use a sincere, professional tone.
```

## A.7 Translation

### A.7.1 Professional Translation

```markdown
Translate the following text from {source_lang} into {target_lang}:

Source text: {text}

Requirements:
- Preserve the original meaning accurately.
- Use idiomatic {target_lang}.
- Terminology reference: {terminology_dict}
- Tone and style: {tone}
```

### A.7.2 Localization

```markdown
Localize the following content for {target_market}:

Original content: {content}

Localization considerations:
- Cultural appropriateness
- Unit conversions
- Date formats
- Expressions that follow local conventions
```

## A.8 Research and Analysis

### A.8.1 Literature Review

```markdown
Write a literature review based on the following sources:

Source list:
{literature_list}

Cover the following:
1. Research background and significance
2. Summary of major findings
3. Comparison of research methods
4. Ongoing debates and gaps in the research
5. Directions for future research
```

### A.8.2 Competitive Analysis

```markdown
Conduct a competitive analysis:

Our product: {our_product}
Competitors: {competitors}

Areas of analysis:
- Feature comparison
- Pricing strategies
- Target users
- Market positioning
- Strengths, weaknesses, opportunities, and threats (SWOT)

Output: A structured analytical report
```

## How to Use These Templates

1. **Choose a template**: Select the template that matches your task.
2. **Fill in the variables**: Replace `{variable}` with the actual content.
3. **Adjust the details**: Adapt the constraints and requirements to your needs.
4. **Test and refine**: Run tests and revise the prompt based on the results.
5. **Save for reuse**: Add effective prompts to your personal template library.
