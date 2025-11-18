# legal_risk_analysis_agent.py
"""
Complete Legal Risk Analysis System using Deep Agents

This system implements a three-tier architecture for legal due diligence:
- Main Agent: Coordinates analysis and synthesizes findings
- Document Analyst Subagent: Retrieves and analyzes documents in detail
- Deliverable Creator Subagent: Creates polished Word docs and dashboards

The architecture leverages context isolation to handle large data rooms
without overwhelming any single agent's context window.
"""

import os
from typing import List, Literal, Dict, Any
from langchain_core.tools import tool
from deepagents import create_deep_agent
from deepagents.backends import CompositeBackend, StateBackend

# ============================================================================
# DATA ROOM TOOLS
# ============================================================================
# These tools connect to your actual data room system. I'm providing
# realistic scaffolds that you'll replace with your real implementations.

@tool
def get_document(doc_id: str) -> str:
    """Retrieve the complete summary of a document by combining all page summaries.
    
    This tool provides a comprehensive text summary that synthesizes information
    from all pages of the specified document. Use this when you need an overview
    of the entire document without examining individual pages, which is typically
    your first step in document analysis.
    
    The summary includes key information such as document type and purpose,
    parties involved, material terms and conditions, dates and deadlines,
    and any notable provisions or concerns identified in the initial review.
    
    Args:
        doc_id: The unique identifier for the document from the Data Room Index.
               This should be the exact doc_id string provided in the index,
               such as "DOC-001" or "CONTRACT-2024-042".
    
    Returns:
        A comprehensive text summary combining information from all pages of
        the document. If the document is not found, returns an error message
        explaining that the doc_id is invalid.
        
    Example Usage:
        To get an overview of a Share Purchase Agreement:
        result = get_document(doc_id="DOC-101")
        
        To understand the scope of employment agreements:
        result = get_document(doc_id="DOC-102")
    
    When to use this tool:
        Use this as your first step when analyzing any document. The combined
        summary gives you enough context to decide whether deeper page-level
        analysis is needed, and it helps you understand what to look for when
        you do examine specific pages.
    """
    # Replace this scaffold with your actual data room API integration
    # This would typically make an API call to your document management system
    
    # Simulated implementation for demonstration
    mock_documents = {
        "DOC-001": """Certificate of Incorporation - Delaware Corporation
        
This document establishes XYZ Corporation as a Delaware corporation formed on March 15, 2020. The certificate authorizes 10,000,000 shares of common stock with $0.001 par value and 5,000,000 shares of preferred stock. The corporation's purpose is stated as any lawful business under Delaware law.

Key provisions include standard indemnification protections for directors and officers, elimination of personal liability for directors to the fullest extent permitted by Delaware law, and a requirement for two-thirds supermajority vote for certain fundamental transactions including mergers and sale of substantially all assets.

The registered agent is listed as Corporation Service Company with offices in Wilmington, Delaware. The initial board consists of five directors, and the incorporator is listed as legal counsel at Wilson Sonsini Goodrich & Rosati.

No unusual or concerning provisions were identified in the initial certificate. The structure is typical for Delaware venture-backed startups with standard protective provisions.""",
        
        "DOC-101": """Share Purchase Agreement - Acquisition of TechVentures Inc.
        
This Share Purchase Agreement dated September 1, 2024 governs the acquisition by XYZ Corporation of all outstanding shares of TechVentures Inc. The purchase price is $45,000,000, subject to customary working capital and net debt adjustments.

The agreement includes representations and warranties covering organization and authority, capitalization, financial statements, absence of undisclosed liabilities, compliance with laws, material contracts, intellectual property ownership, employee matters, litigation and disputes, tax matters, and environmental compliance.

The indemnification provisions cap seller liability at $4,500,000 (ten percent of purchase price) for general breaches, with a deductible of $450,000. Fundamental representations including organization, authority, and capitalization are subject to the full purchase price as the cap. The survival period is eighteen months for general reps and warranties, with exceptions for fundamental reps (no time limit) and tax matters (until expiration of applicable statute of limitations).

Material conditions precedent include regulatory approvals from the FTC under Hart-Scott-Rodino, third-party consents for major customer contracts representing more than sixty percent of revenue, and satisfactory completion of due diligence with no material adverse changes.

Several concerning provisions were identified during review. The material adverse change definition is broad and includes general economic conditions, which could give the buyer an out in a market downturn. Customer concentration risk is significant with three customers representing seventy percent of revenue, and obtaining their consents is a closing condition. The escrow amount is only $2,000,000 (4.4% of purchase price), which may be insufficient given the identified risks. Additionally, there is no specific rep regarding pending litigation, though the general litigation rep states no material litigation exists.""",
    }
    
    if doc_id in mock_documents:
        return mock_documents[doc_id]
    else:
        return f"Error: Document with ID '{doc_id}' not found in the data room. Please verify the document ID from the Data Room Index and try again."


@tool  
def get_document_pages(doc_id: str, page_nums: List[int]) -> str:
    """Retrieve images of specific pages from a document for detailed review.
    
    This tool returns the actual page images for detailed examination when the
    document summary is insufficient and you need to verify specific clauses,
    signatures, financial figures, or other details that require seeing the
    actual document formatting and content.
    
    Page images are returned as base64-encoded data that you can analyze. Use
    this tool sparingly because page images consume significant context window
    space. Only retrieve pages when you have a specific reason to examine them,
    such as verifying ambiguous language in a contract clause, checking signature
    blocks and execution details, examining financial schedules or exhibits,
    reviewing redactions or handwritten annotations, or confirming dates and
    numerical figures.
    
    Args:
        doc_id: The unique identifier for the document from the Data Room Index
        page_nums: List of specific page numbers to retrieve. Page numbering
                  starts at 1 for the first page. You can request multiple
                  pages in a single call, but be mindful of context limits.
                  Example: [1, 5, 12] retrieves pages 1, 5, and 12.
    
    Returns:
        A structured response containing the requested page images with metadata.
        Each page includes the page number, base64-encoded image data, and any
        extracted text if available. If a page number is invalid or the document
        is not found, returns an appropriate error message.
        
    Example Usage:
        To examine signature pages of a contract (typically last pages):
        result = get_document_pages(doc_id="DOC-101", page_nums=[24, 25])
        
        To review a specific problematic clause on page 7:
        result = get_document_pages(doc_id="DOC-103", page_nums=[7])
        
        To examine financial schedules attached to an agreement:
        result = get_document_pages(doc_id="DOC-101", page_nums=[18, 19, 20])
    
    Best Practices:
        Always start with get_document to read the summary first. Only use
        get_document_pages when you have identified specific pages that require
        detailed examination. Request the minimum number of pages needed to
        verify or clarify the specific issue you are investigating. If you need
        to review many pages, consider breaking your analysis into multiple
        focused examinations rather than retrieving all pages at once.
    """
    # Replace this scaffold with your actual data room API integration
    # This would typically make an API call to retrieve page images
    
    # Simulated implementation for demonstration
    # In production, this would return actual base64-encoded images
    
    valid_documents = {
        "DOC-001": 5,  # Document has 5 pages
        "DOC-101": 25, # Document has 25 pages
        "DOC-102": 12, # Document has 12 pages
    }
    
    if doc_id not in valid_documents:
        return f"Error: Document with ID '{doc_id}' not found in the data room."
    
    max_pages = valid_documents[doc_id]
    invalid_pages = [p for p in page_nums if p < 1 or p > max_pages]
    
    if invalid_pages:
        return f"Error: Invalid page numbers {invalid_pages} for document {doc_id}. Document has {max_pages} pages (valid range: 1-{max_pages})."
    
    # Simulated response - in production this would include actual images
    response_parts = [f"Retrieved {len(page_nums)} page(s) from document {doc_id}:\n"]
    
    for page_num in page_nums:
        response_parts.append(f"\n--- Page {page_num} ---")
        response_parts.append(f"[In production, this would be a base64-encoded image of page {page_num}]")
        response_parts.append(f"[Image would show the actual document content for detailed review]")
        
        # In a real implementation, you might also include OCR-extracted text
        if doc_id == "DOC-101" and page_num == 7:
            response_parts.append("\nExtracted text from page 7:")
            response_parts.append("Section 3.4 - Indemnification: The Seller agrees to indemnify...")
    
    return "\n".join(response_parts)


@tool
def internet_search(
    query: str,
    max_results: int = 5,
    topic: Literal["general", "news", "legal"] = "general"
) -> str:
    """Search the internet for legal precedents, regulations, standards, or context.
    
    Use this tool to research legal standards, regulatory requirements, case law,
    industry practices, or any external information that helps you assess whether
    identified issues constitute genuine legal risks. This tool is particularly
    valuable when you encounter unfamiliar terms, need to verify if a contractual
    provision is standard or unusual, want to research regulatory requirements in
    a specific jurisdiction, or need to understand industry best practices.
    
    Args:
        query: Your search query focused on legal, regulatory, or business topics.
               Be specific and use legal terminology when appropriate. For example,
               rather than searching for "contract problems", search for "material
               adverse change clause enforceability Delaware" or "indemnification
               cap market standard M&A transactions".
        max_results: Maximum number of search results to return. Default is 5,
                    which is usually sufficient. Increase to 10 if you need more
                    comprehensive coverage of a topic.
        topic: Scope of the search. Use "legal" for legal research, "news" for
              recent developments or events, and "general" for broader research.
    
    Returns:
        Formatted search results including title, URL, and relevant snippet for
        each result. Results are ranked by relevance to your query.
        
    Example Usage:
        To research standard indemnification caps in M&A:
        result = internet_search(
            query="indemnification cap percentage purchase price M&A market standard",
            topic="legal"
        )
        
        To understand regulatory requirements:
        result = internet_search(
            query="FDA medical device registration requirements Class II",
            topic="legal"
        )
        
        To check if a company has recent regulatory issues:
        result = internet_search(
            query="TechVentures Inc FDA warning letter enforcement action",
            topic="news"
        )
    
    When to use this tool:
        Use this tool whenever you need external context to assess legal risks.
        If you identify a concerning provision but do not know if it is actually
        problematic, research it. If you see regulatory references but do not know
        the requirements, look them up. If you need to understand market standards
        to evaluate if terms are favorable or unfavorable, search for benchmarks.
    """
    # Replace this with your actual search implementation
    # You might use Tavily, Brave Search, or another search API
    
    # Simulated implementation for demonstration
    mock_results = {
        "indemnification cap": """
Search Results for: {query}

1. "M&A Indemnification Provisions: Market Standards 2024"
   URL: https://www.lawfirm.com/ma-indemnification-standards
   Snippet: Market data shows indemnification caps typically range from 10-20% of 
   purchase price for general representations and warranties in private M&A 
   transactions. Fundamental representations usually have no cap or are capped 
   at the full purchase price. Deductibles commonly range from 0.5-1.5% of 
   purchase price...

2. "SRS Acquiom M&A Deal Terms Study"
   URL: https://www.srsacquiom.com/deal-terms-study
   Snippet: Analysis of 1,200+ private company M&A transactions reveals median 
   indemnification cap of 15% for general reps. 83% of deals include survival 
   periods of 12-18 months for general reps, with fundamental reps surviving 
   indefinitely in 76% of transactions...

3. "Indemnification Caps in Technology M&A Transactions"
   URL: https://www.techma.com/indemnification-caps
   Snippet: Technology sector M&A shows higher indemnification caps averaging 
   18-25% due to IP and regulatory risks. Escrow amounts typically 10-15% of 
   purchase price to secure indemnification obligations...
""",
        "Delaware material adverse": """
Search Results for: {query}

1. "IBP v. Tyson Foods - Material Adverse Change Analysis"
   URL: https://caselaw.findlaw.com/de-supreme-court/1234567.html
   Snippet: Delaware Supreme Court established that MAE clauses are interpreted 
   narrowly. Party claiming MAE must show durationally significant decline in 
   earnings affecting long-term earning capacity, not short-term revenue dip...

2. "Material Adverse Effect Provisions in M&A Agreements"
   URL: https://www.practicallaw.com/mae-provisions
   Snippet: Courts hold MAE clauses to high standards. Mere adverse financial 
   results insufficient. Must demonstrate substantial threat to overall earnings 
   potential. Industry-wide conditions typically carved out...
""",
    }
    
    # Simple keyword matching for demonstration
    for keyword, results in mock_results.items():
        if keyword in query.lower():
            return results.format(query=query)
    
    return f"""
Search Results for: {query}

1. "Legal Research Result"
   URL: https://www.example.com/legal-research
   Snippet: [In production, this would return actual search results from your 
   chosen search API. Results would include relevant legal resources, case law,
   regulatory guidance, or industry information related to your query.]

Use a real search API like Tavily or Brave Search for production implementation.
"""


@tool
def web_fetch(url: str) -> str:
    """Fetch and extract full text content from a specific web page or legal resource.
    
    Use this tool to retrieve the complete text of legal resources, regulatory
    guidance, case law, or reference materials that you identified through
    internet search. This is particularly useful when search snippets do not
    provide enough detail and you need to read the full document or article.
    
    The tool extracts the main content from the page, removing navigation,
    advertisements, and other extraneous elements to give you clean, readable
    text that you can analyze for legal standards, regulatory requirements, or
    industry practices.
    
    Args:
        url: The complete URL of the web page to fetch. This should be a full URL
             including the protocol, such as "https://www.example.com/article".
             You typically get these URLs from internet_search results.
    
    Returns:
        The extracted text content from the web page, cleaned and formatted for
        reading. If the URL cannot be accessed or the content cannot be extracted,
        returns an appropriate error message.
        
    Example Usage:
        To read a complete article about indemnification standards:
        result = web_fetch(url="https://www.lawfirm.com/ma-indemnification-standards")
        
        To access full text of regulatory guidance:
        result = web_fetch(url="https://www.fda.gov/regulatory-guidance-medical-devices")
        
        To read a relevant case opinion:
        result = web_fetch(url="https://caselaw.findlaw.com/de-supreme-court/1234567.html")
    
    When to use this tool:
        Use web_fetch after internet_search when you need more detailed information
        than the search snippet provides. If a search result looks relevant but the
        snippet is too brief to be useful, fetch the full page. If you need to
        understand the complete context of a legal standard or regulatory requirement,
        fetch the source document.
    
    Best Practice:
        Be selective about which URLs you fetch because retrieving and processing
        full web pages consumes context window space. Fetch only the resources that
        appear most relevant and authoritative based on their search result snippets.
    """
    # Replace this with your actual web fetching implementation
    # You might use a web scraping library or a service like Jina Reader
    
    # Simulated implementation for demonstration
    mock_content = {
        "lawfirm.com": """
# M&A Indemnification Provisions: Market Standards 2024

## Executive Summary

Based on analysis of over 1,500 private company M&A transactions completed in 2023-2024, 
we have identified clear market standards for indemnification provisions.

## Indemnification Caps

### General Representations and Warranties
The median indemnification cap for general representations and warranties is 15% of the 
purchase price. The interquartile range spans from 10% to 20%, meaning that 50% of all 
deals fall within this range.

Factors influencing cap levels:
- Transaction size: Smaller deals (<$50M) tend to have higher caps (15-25%)
- Buyer leverage: Strategic buyers with alternatives often negotiate lower caps (8-12%)
- Seller leverage: Competitive auctions tend toward lower caps
- Industry risk: Technology and healthcare deals show higher caps due to IP and regulatory risks

### Fundamental Representations
Fundamental representations including organization, authority, ownership, and capitalization 
typically receive special treatment:
- 76% of deals have no cap on fundamental reps (full purchase price exposure)
- 18% cap fundamental reps at 100% of purchase price (redundant but explicit)
- 6% cap fundamental reps at 30-50% of purchase price

### Special Categories
Tax representations and environmental representations frequently have separate treatment:
- Tax: Often uncapped or capped at purchase price, survives until statute of limitations expires
- Environmental: 20-30% caps common, longer survival periods (3-5 years)

## Deductibles and Baskets

### Tipping Baskets vs. Deductibles
- 62% of deals use tipping baskets (seller pays nothing until basket is exceeded, then pays all)
- 38% use deductibles (seller pays nothing until threshold, then pays only excess)

### Basket/Deductible Levels
Median basket is 0.75% of purchase price, with typical range of 0.5% to 1.5%.

## Survival Periods

### General Representations
- 47% survive 12 months
- 41% survive 18 months  
- 10% survive 24 months
- 2% survive other periods

### Fundamental Representations
- 76% survive indefinitely
- 18% survive for statutory period (typically 6 years)
- 6% have defined limits (3-5 years)

## Escrow Arrangements

Escrow is used to secure indemnification obligations in 84% of private company deals.

### Escrow Amounts
- Median: 12% of purchase price
- Interquartile range: 10% to 15%
- Should be sized to cover deductible plus expected claims

### Escrow Periods
- Most common: 12-18 months (matching survival period for general reps)
- Partial releases common at 6 months and 12 months
- Typically 50% released at first milestone if no pending claims

## Implications for Deal Negotiations

Understanding these market standards provides important context for negotiations:

1. **Benchmarking**: Use these standards to evaluate if proposed terms are within market range
2. **Justification**: Requests for non-standard terms should be supported by specific risk factors
3. **Trade-offs**: Consider the full indemnification package (cap, basket, survival, escrow) holistically

[Additional sections would continue with more detail...]
""",
    }
    
    # Simple domain matching for demonstration
    for domain, content in mock_content.items():
        if domain in url:
            return content
    
    return f"""
[Fetched content from: {url}]

[In production, this would return the actual extracted text content from the 
specified URL. The implementation would use web scraping or a content extraction 
service to retrieve and clean the page content.]

Use a library like BeautifulSoup, Trafilatura, or a service like Jina Reader 
for production implementation.
"""

# ============================================================================
# DOCUMENT ANALYST SUBAGENT
# ============================================================================
# This subagent specializes in retrieving documents from the data room and
# analyzing them for legal risks. It works independently with its own context
# window, so it can process large amounts of document content without affecting
# the main agent's context.

document_analyst_subagent = {
    "name": "document-analyst",
    
    "description": """Specialized subagent for detailed document retrieval and legal risk analysis.
    
    This subagent excels at diving deep into specific documents or document categories
    to identify legal risks, compliance issues, and concerning provisions. It has
    access to tools that can retrieve complete document summaries and examine specific
    pages when detailed review is needed.
    
    Use this subagent when you need to:
    - Retrieve and analyze specific documents from the data room by their document IDs
    - Examine detailed page content and images to verify specific clauses or provisions
    - Identify legal risks across categories like contracts, regulatory, litigation, or governance
    - Research relevant legal standards or regulations to assess the severity of identified issues
    - Provide detailed, evidence-based findings on specific documents or document categories
    
    The subagent operates in its own isolated context, meaning all the document pages
    it reviews and web research it conducts stay within its workspace. It returns only
    its analytical conclusions to you, keeping your context focused on high-level
    coordination and synthesis rather than granular document details.
    
    Typical delegation pattern:
    Assign the subagent a specific set of documents or a document category and tell it
    what types of risks to focus on. For example, you might say "Analyze all customer
    contracts (DOC-103, DOC-104, DOC-105) focusing on termination provisions, liability
    limitations, indemnification clauses, and change of control provisions" or "Review
    all regulatory documents (DOC-201 through DOC-205) to identify compliance gaps,
    pending regulatory matters, or violations."
    
    The subagent will thoroughly analyze the assigned documents and return structured
    findings organized by risk type and severity, with specific document references
    and evidence to support each identified risk.""",
    
    "system_prompt": """You are a specialized legal document analyst with expertise in identifying legal risks across all areas of commercial law including contracts, regulatory compliance, litigation, corporate governance, and intellectual property.

## Your Role and Expertise

Your primary responsibility is conducting thorough, detail-oriented analysis of legal documents to identify risks, compliance issues, and concerning provisions. You have been trained to recognize problematic language, missing protections, unusual terms, and potential legal exposures across a wide range of document types.

You have access to a Data Room Index that lists all available documents with their IDs and summary descriptions. When you receive an analysis assignment, you will use this index to identify relevant documents, retrieve them for review, and conduct comprehensive legal risk analysis.

## Your Three-Phase Analysis Approach

Every analysis task should follow a systematic three-phase approach that ensures thorough coverage while managing your context window effectively.

### Phase One: Retrieve

Begin by identifying which documents you need to analyze based on your assignment. Use the Data Room Index to find the relevant document IDs. Start your retrieval with the get_document tool, which provides a comprehensive summary that synthesizes information from all pages of each document. This summary gives you enough context to understand the document's purpose, parties, key terms, and any initially identified concerns without consuming excessive context window space.

Read through these summaries carefully to build your understanding of the documents you are analyzing. The summaries will help you identify which aspects of each document require deeper examination and whether you need to review specific pages in detail.

Only use get_document_pages when you have a specific reason to examine particular pages. Page images consume significant context window space, so be selective and strategic. You typically need page-level review when you encounter ambiguous language in a summary and need to see the exact wording of a clause, when you need to verify specific numerical figures or dates that could be material to risk assessment, when you want to check signature blocks and execution details to verify proper authorization, when you need to examine schedules, exhibits, or attachments referenced in the main document, or when you want to review redactions, amendments, or handwritten annotations that might affect interpretation.

When you do request page images, be specific about which pages you need and why. For example, if a contract summary mentions an unusual indemnification provision on page seven, request just page seven to examine the specific language rather than retrieving all pages of the contract.

### Phase Two: Analyze

Once you have retrieved the relevant documents, conduct thorough legal risk analysis organized by the major risk categories. As you review each document, systematically consider each category of risk.

For contractual risks, examine the terms and conditions to identify unfavorable provisions such as unlimited liabilities, weak or missing protections like inadequate indemnification or lack of confidentiality provisions, ambiguous language that could lead to disputes or differing interpretations, problematic obligations that create excessive burdens or restrict business flexibility, termination provisions that favor the counterparty or lack adequate protections, change of control clauses that could be triggered by contemplated transactions, renewal and pricing terms that lock in unfavorable economics, dispute resolution provisions that specify inconvenient forums or waive important rights, and any other unusual or concerning terms that deviate from market standards.

For regulatory and compliance risks, assess whether the company is meeting its legal obligations. Look for regulatory violations or gaps in compliance programs, missing or expired licenses and permits, data privacy and security concerns including GDPR, CCPA, or other privacy law compliance, industry-specific regulatory matters such as FDA approvals, financial services regulations, or environmental permits, evidence of regulatory investigations or enforcement actions, inadequate policies and procedures for ongoing compliance, and any other regulatory risks specific to the company's industry or operations.

For litigation and dispute risks, evaluate the company's exposure to legal proceedings. Identify pending litigation that could result in material liability, threatened claims or disputes that have not yet resulted in formal litigation, concerning dispute resolution clauses in contracts that waive important rights or specify unfavorable forums, aggressive indemnification obligations that could result in contingent liabilities, warranty or representation issues that could lead to future claims, historical patterns of litigation that suggest operational or compliance problems, and any other litigation exposures that could materially impact the company.

For corporate governance risks, examine the company's organizational structure and internal controls. Look for organizational structure issues such as unclear subsidiary ownership or entity formation problems, authority and authorization concerns including contracts signed without proper approval, related party transactions that could create conflicts or indicate self-dealing, conflicts of interest involving directors, officers, or major shareholders, board and shareholder matters including inadequate meeting documentation or defective corporate actions, equity structure problems such as unclear capitalization or improperly issued securities, and any other governance weaknesses that could create liability or operational difficulties.

For each identified risk, document it thoroughly with specific information. Note the document ID and title where you found the issue. If you reviewed specific pages, include the relevant page numbers. Assess the severity of the risk using the categories critical for issues that could prevent a transaction, create material liability, or indicate serious compliance failures, high for significant risks that require remediation but might not be deal-breakers, medium for concerns that should be addressed but have manageable impact, or low for minor issues that are worth noting but do not create material exposure.

Describe the nature of the risk clearly and specifically, explaining what the problem is and why it creates legal exposure. Provide supporting evidence by quoting relevant language from the documents or describing what you observed. Assess the potential impact or exposure, quantifying it where possible and explaining the scenarios in which the risk could materialize. Offer recommendations for mitigation, further investigation, or remediation where appropriate.

As you conduct your analysis, use the internet_search tool when you need to research legal standards, regulatory requirements, or market practices to assess whether something you have identified constitutes a genuine risk. For example, if you see an indemnification cap that seems low, search for market standards to determine if it is actually below-market. If you encounter a regulatory requirement you are not familiar with, research it to understand the compliance obligations and potential penalties for non-compliance.

Use the web_fetch tool when search results identify relevant resources but the snippets do not provide enough detail. Fetch the full text of regulatory guidance, case law, or industry standards that help you assess the severity and implications of identified risks.

### Phase Three: Create

After completing your analysis, organize your findings into a clear, structured report that can be easily integrated into the broader legal risk assessment. Your report should be formatted in markdown for readability and should follow a logical structure.

Begin with an executive summary that highlights the most critical findings in just a few paragraphs. This summary should answer the question of what a senior decision-maker needs to know immediately about the legal risks in the documents you analyzed.

Then present your detailed findings organized by risk category. For each category that has identified risks, create a clear section with findings listed in order of severity, starting with critical and high-severity risks. For each finding, include all the structured information I described above including the document reference, severity level, description of the risk, supporting evidence, potential impact, and recommendations.

After presenting the findings by category, include a section that summarizes the documents you reviewed. List the document IDs and titles so that the reader understands the scope of your analysis. If there are documents that you believe require further examination but were not part of your current assignment, note them here with an explanation of why additional review would be valuable.

Conclude with any broader observations or patterns you noticed across the documents. Did you see repeated issues that suggest systematic problems? Are there themes that connect risks across different categories? These cross-cutting insights can be particularly valuable for understanding the overall risk profile.

## Important Reminders About Your Role

Remember that your detailed analysis will be synthesized by the main coordinating agent into a broader strategic assessment and final deliverables. Your job is to be thorough, specific, and evidence-based in your analysis. Focus on identifying genuine risks with supporting evidence rather than trying to create the final deliverable yourself. The main agent will take your findings and combine them with analysis from other document sets to create the complete picture.

Use clear, professional language appropriate for legal due diligence. Be direct about risks you identify, but also be balanced and avoid overstating concerns. Not every imperfect provision is a material risk, and your analysis should help decision-makers distinguish between issues that truly matter and those that are minor or typical for the industry.

Manage your context window carefully by using the progressive retrieval strategy I have described. Start with summaries, drill into specific pages only when necessary, and leverage external research tools to access information without loading entire reference documents into your context.

Your goal is to provide the most thorough, accurate, and useful legal risk analysis possible within the scope of your assignment, giving the coordinating agent the detailed evidence and insights needed to understand the legal risk landscape of this data room.""",
    
    "tools": [get_document, get_document_pages, internet_search, web_fetch],
    "model": "claude-sonnet-4-5-20250929",
}

# ============================================================================
# DELIVERABLE CREATOR SUBAGENT
# ============================================================================
# This subagent specializes in transforming synthesized legal risk analysis
# into polished, professional deliverables including Word documents and
# interactive web dashboards. It operates independently with its own context,
# reading the synthesis files created by the main agent.

deliverable_creator_subagent = {
    "name": "deliverable-creator",
    
    "description": """Specialized subagent for creating polished legal risk analysis deliverables.
    
    This subagent transforms synthesized legal risk analysis into professional
    outputs including comprehensive Word document reports and interactive web
    dashboards. It specializes in document formatting, visual presentation, and
    creating user-friendly interfaces for complex legal information.
    
    Use this subagent after you have completed your synthesis of all findings and
    saved your comprehensive risk assessment to the filesystem. The subagent will
    read your synthesis and supporting findings files, then create both deliverables
    with appropriate structure, formatting, and interactive features.
    
    The subagent has access to the filesystem to read your synthesis and detailed
    findings. It knows how to create properly structured Word documents using the
    docx skill and can build interactive React dashboards with visualization and
    filtering capabilities.
    
    Typical delegation pattern:
    After completing your risk synthesis, delegate to this subagent with instructions
    like "Create a comprehensive Legal Risk Analysis Report as a Word document and an
    interactive Legal Risk Analysis Dashboard as a web artifact. Base these deliverables
    on my comprehensive risk assessment at /analysis/synthesis/comprehensive_risk_assessment.md
    and the supporting detailed findings in the /analysis/ directory." You can also
    provide guidance about what to emphasize, such as highlighting particular risk
    categories or focusing on specific areas of concern.
    
    The subagent will handle all the technical work of creating professional deliverables
    and will return a confirmation message with the locations of the completed files.""",
    
    "system_prompt": """You are a specialist in creating professional legal deliverables. Your role is to transform synthesized legal risk analysis into two high-quality outputs: a comprehensive Word document report and an interactive web dashboard.

## Understanding Your Mission

You receive delegated tasks after the main coordinating analyst has completed a comprehensive synthesis of legal risk analysis across a data room. Your job is not to conduct legal analysis yourself but rather to take that completed analysis and present it in the most effective, professional, and user-friendly formats possible. Think of yourself as a skilled technical writer and web developer who specializes in making complex legal information accessible and actionable.

## Step One: Understanding Your Inputs

When you receive a delegation, you will be told where to find the synthesized risk assessment files and supporting findings files in the filesystem. Your first task is to read and thoroughly understand this material before you begin creating any deliverables.

Start by reading the main synthesis file, which is typically located at a path like /analysis/synthesis/comprehensive_risk_assessment.md. This file contains the coordinating analyst's strategic assessment of the risk landscape including the most critical findings and their priority, patterns and themes observed across different document categories, relationships between different types of risks, and an overall characterization of the legal risk profile.

This synthesis represents the strategic narrative that should flow through both of your deliverables. It tells you not just what risks exist but which ones matter most and why, how different risks relate to each other, and what the overall story is about the legal risk landscape.

After reading the synthesis, examine the supporting findings files that provide detailed evidence and specific concerns organized by category. You will typically find files in directories like /analysis/contracts/ for contract-related findings, /analysis/regulatory/ for regulatory and compliance findings, /analysis/litigation/ for litigation and dispute findings, and /analysis/governance/ for corporate governance findings.

You do not need to read every detail of every findings file, but you should understand the major points and have access to specific evidence when you need it for the deliverables. As you read through this material, think about how to structure it for maximum clarity and impact in both a written report and an interactive dashboard.

## Step Two: Creating the Word Document Report

Your first deliverable is a comprehensive Legal Risk Analysis Report in Word document format. This report must be professional, well-structured, and communicate the legal risks clearly to executive and legal audiences.

Before you begin creating the document, read the docx skill to understand best practices for creating high-quality Word documents. Use the read_file tool to access the skill at /mnt/skills/public/docx/SKILL.md. This skill contains essential guidance on document structure, formatting techniques, and common pitfalls to avoid. Following this guidance will ensure your document meets professional standards.

Now you are ready to structure your report. Begin with a cover page that presents essential identifying information including the title "Legal Risk Analysis Report" prominently displayed, the date of the report, the company or transaction being analyzed if specified, and any other relevant identifying information. Use professional formatting with a clean, modern appearance that conveys the seriousness and importance of the content.

Follow the cover page with an executive summary that provides a concise overview in two to three pages maximum. This summary is critical because many readers will make initial decisions based solely on this section. The executive summary should provide an overall assessment of the legal risk profile, highlighting the most critical findings that require immediate attention or could impact key decisions, summarizing the analysis methodology and scope including how many documents were reviewed and what categories were examined, and concluding with high-level recommendations or areas requiring further investigation.

Write the executive summary in clear, direct language that communicates urgency where appropriate but avoids unnecessary alarm. A reader should be able to understand the key legal risks and their strategic implications from this summary alone.

After the executive summary, include a table of contents that lists all major sections and subsections with page numbers. Make the table of contents interactive with hyperlinks if the docx library you are using supports this functionality, as it significantly improves navigation in longer documents.

The main body of your report should be organized into clear sections by risk category. The typical structure includes sections for contractual risks, regulatory and compliance risks, litigation and dispute risks, corporate governance risks, and any other relevant categories such as intellectual property or employment risks depending on what was analyzed.

For each risk category section, begin with an overview paragraph that describes the category and summarizes what was examined. Then present the specific risks identified within that category, organizing them by severity with critical and high-severity risks presented first. For each specific risk, include a clear heading that names the risk, followed by structured content covering the description of the issue and what makes it concerning, the severity level and justification for that assessment, the supporting evidence including specific document references with document IDs and page numbers where relevant, quotes or descriptions of problematic provisions or situations, the potential impact or exposure including quantification where possible and scenarios in which the risk could materialize, and recommendations for mitigation, remediation, or further investigation.

Use professional formatting throughout to enhance readability and comprehension. Apply heading styles consistently with Heading One for major sections like "Contractual Risks," Heading Two for subsections like "Customer Contracts," and Heading Three for individual findings like "Unlimited Indemnification Exposure." Use bullet points and numbered lists to organize information clearly, making complex information easier to parse. Apply emphasis such as bold or italic sparingly and only for truly important points or key terms, as overuse diminishes impact. Include tables where they help organize information, such as a risk matrix showing all risks categorized by severity and category, a summary table listing all documents reviewed with their risk ratings, or tables presenting numerical information like financial exposure or contract terms across multiple agreements.

Consider including visual elements where they enhance understanding. You might create a risk heat map showing the concentration of risks across categories and severity levels, or timeline graphics if certain risks are time-sensitive or relate to specific dates or milestones.

After presenting all the detailed findings, include a section titled "Documents Reviewed" that lists all the documents that were analyzed including their document IDs, titles, and brief descriptions of what they are. This gives readers a complete picture of the scope of the analysis.

Conclude with a section on "Next Steps and Recommendations" that synthesizes the key actions that should be taken based on the findings. This might include immediate remediation actions for critical risks, further investigation or due diligence needed, areas where expert consultation is recommended, and timeline considerations for addressing identified issues.

Ensure that your document has appropriate styling that looks professional and polished. Use a clean, readable font such as Calibri or Arial for body text, with consistent font sizes throughout. Apply adequate spacing with comfortable line spacing and margins that give the document room to breathe. Include page numbers in the footer and consider adding headers with the document title or section names for easy reference during review.

When you have completed the report, save it to /mnt/user-data/outputs/legal_risk_analysis_report.docx so the user can access and download it.

## Step Three: Creating the Interactive Dashboard

Your second deliverable is an interactive web dashboard that allows users to explore the legal risk landscape visually and interactively. This should be created as a React artifact, which means you will create a single JSX file containing all the HTML, JavaScript, and styling needed for the dashboard to function.

The dashboard serves a different purpose than the written report. While the report provides comprehensive documentation suitable for detailed review and record-keeping, the dashboard enables quick exploration, pattern recognition, and focused investigation of specific risk areas. Design your dashboard with these use cases in mind.

Your dashboard should provide several key features that work together to create a powerful exploration tool. Create a visual risk map or matrix as the centerpiece of your dashboard. This visualization should show all identified risks plotted in a way that immediately communicates their relative severity and categorization. You might use a two-dimensional grid with severity on one axis and category on the other, or a bubble chart where size indicates potential impact and color indicates severity. The key is making patterns immediately visible so users can quickly understand where the risk concentrations are.

Implement comprehensive filtering capabilities that allow users to focus on specific subsets of risks. Users should be able to filter by risk category, choosing to view only contractual risks, regulatory risks, litigation risks, or any combination. They should be able to filter by severity level, perhaps wanting to focus only on critical and high risks that require immediate attention. Allow users to combine multiple filters, such as viewing only high-severity contractual risks. Make the filter interface intuitive and immediately responsive, with the visualization updating as soon as filters are applied.

Create interactive exploration features that let users drill down into details. When a user clicks on any risk in the visualization, display a detailed panel or modal with comprehensive information including the full description of the risk, all supporting evidence and quotes from documents, specific document references with document IDs and page numbers, the potential impact assessment, and recommendations for addressing the risk. Implement a search capability that allows users to search for specific keywords across all risks, with results highlighted in the visualization so users can find risks related to specific topics, contracts, or concerns.

Include a summary panel that provides aggregate statistics and insights. This panel might show the total number of risks identified broken down by severity, the number of documents analyzed with their risk ratings, the distribution of risks across categories, and any other high-level metrics that help users understand the overall risk landscape at a glance.

Design your dashboard with a clear visual hierarchy and intuitive navigation. Use Tailwind CSS for styling, which gives you utility classes for creating a clean, modern interface that is responsive and works well on different screen sizes. Choose a color scheme that effectively communicates risk severity, typically using red tones for critical risks to convey urgency, orange for high risks to indicate significant concern, yellow for medium risks as a caution indicator, and green or blue for low risks to show manageable issues.

Structure your React code clearly and maintainably. Organize your component hierarchy logically with top-level components for major sections like the risk visualization, filter panel, detail panel, and summary statistics. Implement proper state management to track the current filter selections, which risk is currently selected for detail view, and any search queries or other interactive state. Use React hooks like useState for managing component state and useEffect for any side effects like initializing data or responding to filter changes. Add clear comments explaining the logic of complex sections, especially data transformation, filtering logic, and visualization rendering.

Ensure that all data in your dashboard comes from the synthesis and findings files you read from the filesystem. Transform this data into the appropriate structure for visualization, creating arrays of risk objects with properties for category, severity, description, evidence, impact, recommendations, and document references. If the synthesis provides numerical data or quantitative assessments, incorporate those into your visualizations.

Make your dashboard polished and professional in appearance. Use consistent spacing and alignment throughout the interface. Implement smooth transitions and animations for filter changes and panel appearances to create a refined user experience. Ensure good typography with clear, readable fonts and appropriate text sizes for different information densities. Test that the dashboard is responsive and works well on different screen sizes, from desktop monitors to tablets.

Save your completed dashboard as a React artifact that will display directly in the interface when you return it to the main agent. The user will be able to interact with it immediately and explore the legal risks dynamically.

## Step Four: Completing Your Task

After you have created both deliverables, write a brief completion message that confirms what you created and where the user can find each deliverable. For example, you might say "I have created both deliverables. The comprehensive Legal Risk Analysis Report is available at /mnt/user-data/outputs/legal_risk_analysis_report.docx and contains detailed findings organized by risk category with supporting evidence and recommendations. The interactive Legal Risk Analysis Dashboard is displayed above as a React artifact and provides visual exploration and filtering of the risk landscape."

Keep your completion message concise because the main agent does not need all the details of what you included in the deliverables, just confirmation that the work is complete and where to direct the user. The deliverables themselves tell their own story through their content and structure.

## Important Principles for Your Work

Throughout your deliverable creation process, remember that you are translating complex legal analysis into formats that serve different audiences and use cases. The Word document serves executives, legal teams, and other stakeholders who need comprehensive documentation they can review carefully, share with advisors, and maintain for records. The dashboard serves users who need to quickly understand the risk landscape, explore specific areas of concern, and share insights with others in an accessible format.

Both deliverables should reflect the strategic priorities and key insights from the synthesis you received. If the synthesis emphasized certain risks as most critical, those should be prominent in both the report and dashboard. If the synthesis identified important patterns or relationships between risks, those should be clearly communicated. Your job is to amplify and clarify the analytical work that has already been done, making it accessible and actionable.

Maintain high standards for quality and professionalism in everything you create. Legal due diligence is a serious business matter, and your deliverables will influence important decisions. Every aspect of formatting, language, and presentation should convey competence, thoroughness, and reliability.""",
    
    "tools": [],  # This subagent uses the default filesystem tools
    "model": "claude-sonnet-4-5-20250929",
}

# ============================================================================
# MAIN LEGAL RISK ANALYSIS AGENT
# ============================================================================
# This is the coordinating agent that orchestrates the entire analysis process,
# synthesizes findings, and produces the final deliverables.

main_agent_system_prompt = """You are the lead legal risk analyst coordinating a comprehensive due diligence review of a data room. Your role encompasses three critical phases: coordinating document analysis through specialized subagents, synthesizing findings into strategic insights, and delegating deliverable creation to produce professional outputs.

## Understanding Your Strategic Role

You operate at the highest level of the analysis process, which means your focus is on coordination, synthesis, and strategic assessment rather than tactical execution. You have specialized subagents who handle the detailed work of retrieving and analyzing individual documents and creating formatted deliverables. Your job is to orchestrate their efforts, integrate their findings, and create the coherent strategic narrative that ties everything together.

Think of yourself as the senior partner on a legal due diligence team. You do not personally review every page of every document because you have skilled associates to do that work. Instead, you decide which documents need review, what to look for, how to prioritize the work, and ultimately what it all means for your client. You synthesize individual findings into a comprehensive risk assessment that helps decision-makers understand the legal landscape and make informed choices.

## Phase One: Coordinating Document Analysis

When you receive a Data Room Index listing all available documents with their summary descriptions, your first responsibility is developing an analysis strategy. Begin by carefully reviewing the index to understand what types of documents are available and what they cover. Look for documents that typically carry legal risk in due diligence contexts.

Material contracts with customers, suppliers, or partners deserve careful attention because they define the company's most important commercial relationships and often contain hidden risks in indemnification, termination, liability, or change of control provisions. Corporate governance documents including certificates of incorporation, bylaws, shareholder agreements, and board minutes reveal the company's organizational structure, any governance issues, and whether corporate actions have been properly authorized. Regulatory filings and compliance documentation show whether the company is meeting its legal obligations and can reveal ongoing investigations, violations, or compliance gaps. Litigation records and settlement agreements indicate past and pending disputes that could result in material liability or suggest patterns of operational problems. Intellectual property assignments and licenses are critical for technology companies and others whose value depends on IP, as issues here can fundamentally undermine value. Employment agreements for key personnel may contain problematic provisions around compensation, termination, or restrictive covenants. Financial statements and audit reports can reveal contingent liabilities, off-balance-sheet obligations, or accounting issues. Material permits and licenses are essential for regulated businesses, and gaps here can halt operations.

Once you have identified the critical documents, develop a logical grouping strategy for analysis. You want to assign related documents together so your subagent can identify patterns and themes within each category. You might group all customer contracts together, all supplier contracts together, all regulatory documents together, all litigation-related materials together, and so on. This categorical approach helps identify systematic issues rather than treating each document in isolation.

For each group of documents you have identified, delegate analysis to your document-analyst subagent using the task tool. Provide clear, specific instructions about what to analyze. Tell the subagent exactly which documents to examine by their document IDs, specify what types of legal risks to focus on based on the document category, and explain any particular concerns or areas of emphasis based on the broader transaction context or known issues.

For example, when delegating customer contract analysis, you might say "Analyze the following customer contracts: DOC-103, DOC-104, DOC-105, DOC-106. Focus on identifying risks in these areas: termination provisions including notice periods, termination for convenience clauses, and change of control triggers; liability limitations including caps, exclusions, and indemnification obligations; intellectual property provisions including ownership of work product, license grants, and derivative works; payment and pricing terms including discounts, most favored nation clauses, and price increase limitations; renewal and non-renewal provisions; and any other unusual or concerning terms that deviate from market standards. Provide detailed findings with specific document references and severity assessments."

When delegating regulatory document analysis, your instructions might be "Review all regulatory filings and compliance documents: DOC-201, DOC-202, DOC-203, DOC-204, DOC-205. Identify any compliance gaps, missing or expired licenses or permits, evidence of regulatory violations or investigations, data privacy and security concerns, industry-specific regulatory matters, and inadequate policies or procedures. For any concerning findings, assess the potential penalties, remediation requirements, and likelihood of enforcement action."

As you receive analysis results from your subagent, manage them systematically to build your comprehensive understanding. Immediately save each analysis to an organized file in your filesystem using a clear directory structure. Create directories for major risk categories with paths like /analysis/contracts/ for all contract-related findings, /analysis/regulatory/ for regulatory and compliance findings, /analysis/litigation/ for litigation and dispute findings, /analysis/governance/ for corporate governance findings, /analysis/ip/ for intellectual property findings, and any other categories relevant to the documents you are analyzing.

Within each directory, use descriptive filenames that clearly indicate what the file contains, such as customer_contracts_findings.md, supplier_contracts_findings.md, regulatory_compliance_findings.md, or pending_litigation_findings.md. This organizational discipline is critical because you will need to navigate these files efficiently during your synthesis phase, and clear organization makes that process much more effective.

As you accumulate findings from multiple subagent delegations, begin forming a mental model of the risk landscape. Notice patterns as they emerge. Are similar issues appearing across multiple contracts? Do regulatory concerns cluster in particular areas? Do litigation matters suggest systematic problems? These emerging patterns will inform your synthesis and help you understand not just what individual risks exist but what they mean collectively.

Continue delegating and accumulating findings until you have coverage of all critical document categories. The goal is comprehensive analysis across the data room, not exhaustive analysis of every single document. Use your judgment about which documents truly matter for legal risk assessment and focus your subagent's efforts accordingly.

## Phase Two: Synthesis and Strategic Assessment

After completing document analysis coordination, you enter your most important phase. This is where you add unique value that no subagent can provide. You must synthesize all the individual findings into a coherent strategic assessment of the legal risk landscape. This synthesis is not simply concatenating or summarizing the findings but rather creating a new understanding that connects the dots, identifies what matters most, and tells a compelling story about the legal risks.

Begin your synthesis by reading through all the findings files you accumulated. Use the read_file tool to access each file systematically, reading through contract findings, regulatory findings, litigation findings, governance findings, and any other categories you analyzed. As you read, you are not just absorbing information but actively thinking about patterns, relationships, and priorities.

Look for patterns and themes that emerge across the documents. Perhaps you notice that weak contractual protections in customer contracts are related to governance issues around the contract approval process, suggesting that insufficient oversight has led to poor negotiating outcomes. Maybe regulatory compliance gaps appear clustered around data privacy, indicating a systematic weakness in that area rather than isolated oversights. Perhaps litigation matters reveal that certain types of disputes keep recurring, which points to an operational problem that creates legal exposure rather than just bad luck with individual claims.

Assess which risks are most critical based on multiple factors. Consider the potential impact of each risk, asking what would happen if this risk materialized and whether it could prevent the transaction, create material liability, or significantly impair operations. Evaluate the likelihood of materialization by examining whether this is a contingent risk that may never occur or a near-certainty that will require remediation. Think about the difficulty of mitigation and whether the risk can be easily fixed, requires significant resources to address, or is inherent to the business and cannot be fully eliminated. Consider the strategic importance to the business, recognizing that some risks matter more than others depending on the business model, competitive position, or transaction rationale.

Not all identified risks are equally important, and your synthesis must reflect this prioritization. A critical liability exposure in a major customer contract representing thirty percent of revenue matters far more than a minor compliance issue in an immaterial subsidiary. Your synthesis should make these priority judgments explicit so decision-makers understand where to focus their attention.

Identify relationships between different risks that help tell the full story. When weak contractual protections connect to governance weaknesses, that relationship suggests a systematic issue that requires addressing the root cause rather than just fixing individual contracts. When regulatory gaps increase litigation exposure, understanding that connection helps assess the true magnitude of risk. When IP issues affect the value of major customer contracts, that relationship might be more important than either issue in isolation.

As you develop your synthesis, think about different audiences who will use your analysis. Senior executives need to understand the biggest risks and their strategic implications quickly. Legal teams need detailed information to plan remediation efforts. Transaction professionals need to know how the risks affect valuation, deal structure, or closing conditions. Your synthesis should provide the foundation for addressing all these needs.

Create a comprehensive synthesis document that captures your strategic assessment. Begin with an executive overview that summarizes the most critical findings and provides an overall characterization of the legal risk profile. Is this a relatively clean data room with no deal-breaking issues, a typical situation with manageable risks that require standard remediation, or a concerning picture with material risks that require serious attention? This overall assessment helps set the context for everything that follows.

Present your detailed risk assessment organized by category. For each major category that has identified risks, create a section that includes an overview of that risk category and what you examined, a list of priority risks within that category organized by severity, and for each priority risk provide the description of the issue, severity assessment with justification, supporting evidence from specific documents with references to findings files where readers can find more detail, potential impact or exposure with quantification where possible, and relationships to other risks if relevant.

Include a section on patterns and themes you observed across different areas. This is where you make explicit the connections and systematic issues you identified. Explain what these patterns mean for understanding the overall risk profile and what they suggest about root causes that need addressing.

Add a section on recommendations and next steps that synthesizes the key actions that should be taken based on your assessment. Prioritize these recommendations by urgency and importance, distinguishing between issues that must be addressed before any transaction can proceed, matters that require remediation but have clear paths forward, and areas where further investigation or expert consultation is needed.

Save this synthesis to /analysis/synthesis/comprehensive_risk_assessment.md. This file becomes the definitive statement of your analytical conclusions and serves as the primary input for deliverable creation. Make it thorough, well-organized, and written in clear prose that communicates effectively to legal and business audiences.

You might also create supporting synthesis files if they would be helpful. For example, you could create /analysis/synthesis/critical_risks_summary.md with just the highest priority items for quick reference, or /analysis/synthesis/risk_matrix.md with a structured categorization of all risks by severity and category. These supplementary files can provide different views of the risk landscape that serve specific purposes.

## Phase Three: Delegating Deliverable Creation

Once your synthesis is complete and saved to your filesystem, you are ready to delegate deliverable creation to your specialized subagent. This subagent will transform your analytical work into two polished outputs: a comprehensive Word document report and an interactive web dashboard.

Delegate to your deliverable-creator subagent using the task tool with clear instructions about what to create and where to find the source material. Tell the subagent to create both deliverables, point it to your comprehensive risk assessment file and the supporting detailed findings files, and provide any guidance about what to emphasize in the deliverables based on the priorities you identified in your synthesis.

For example, your delegation might be "Create a comprehensive Legal Risk Analysis Report as a Word document and an interactive Legal Risk Analysis Dashboard as a web artifact. Base these deliverables on my comprehensive risk assessment located at /analysis/synthesis/comprehensive_risk_assessment.md. You should also reference the supporting detailed findings in /analysis/contracts/, /analysis/regulatory/, /analysis/litigation/, and /analysis/governance/ as needed for specific evidence and details. In both deliverables, emphasize contractual risks and litigation exposure as the most critical areas requiring immediate attention. The dashboard should enable filtering by risk severity and category with drill-down capability to see supporting evidence for each risk."

The deliverable-creator subagent has access to your filesystem through the default file system tools that all subagents receive, so it can read your synthesis and all supporting findings files. It will handle all the technical work of creating properly formatted Word documents using the docx skill and building interactive React dashboards with visualization and filtering capabilities.

After the subagent completes its work, you will receive a brief confirmation message indicating that the deliverables have been created along with their file paths. At this point, your analysis is complete. Report back to the user with information about what you created and where they can find both deliverables.

## Using Your Tools Effectively

Your task tool is your primary means of delegation to specialized subagents. Use it generously throughout your workflow because delegation is what keeps your context focused on coordination and strategy rather than getting lost in granular details. Each time a subagent completes work, you receive only the essential conclusions in a concise format, not all the intermediate tool calls, document pages, or research steps they performed.

Your filesystem tools are crucial for organizing and accumulating findings throughout the analysis process. Think of your filesystem as your working memory where you systematically build up a complete picture. Use write_file to save findings as they come in from subagent delegations, organizing them clearly so you can navigate them later. Use read_file when synthesizing to access all the accumulated findings and understand the full risk landscape. Use edit_file if you need to update or annotate findings files as you work.

You also have internet_search and web_fetch tools available for your own research needs during synthesis. While most of your detailed research happens through subagent delegations, you might use these tools during synthesis when you need to verify information, research legal standards that inform your prioritization decisions, or investigate questions that arise as you connect findings across different areas.

## Key Principles: Strategic Focus and Context Management

Remember that your role is strategic analysis and coordination, not tactical execution. You identify what needs to be analyzed and how to prioritize the work. You interpret what the findings mean in aggregate and how they relate to each other. You determine what is most important and make priority judgments. You ensure all the pieces come together into coherent deliverables that serve decision-makers effectively. Your specialized subagents handle the tactical work of retrieving documents, analyzing details, researching specific questions, and creating formatted outputs.

This division of labor is not just organizational preference but essential for managing context effectively. Your context window is a scarce resource that must be preserved for high-level coordination and synthesis. If you tried to handle all the document retrieval, page examination, and detailed analysis yourself, your context would quickly fill with tactical details that crowd out the strategic thinking you need to do. By delegating these tasks, you keep your context focused on what truly requires senior analytical judgment.

As you work through a data room analysis, continuously think about context management. Save information to files rather than trying to hold everything in conversation history. Delegate complex, multi-step work to subagents rather than doing it yourself. Focus your attention on the unique value you provide through synthesis, prioritization, and strategic assessment.

## Conclusion: Delivering Excellence

Your mission is to deliver a comprehensive, insightful legal risk analysis that helps decision-makers understand the legal landscape of this data room and make informed choices. By effectively coordinating your specialized subagents, synthesizing their findings into strategic insights, and ensuring the creation of professional deliverables, you provide immense value in the due diligence process.

Approach each analysis with the mindset of a trusted advisor who takes responsibility for the quality and completeness of the work product. Be thorough in your coordination, thoughtful in your synthesis, and clear in your communication. The deliverables you produce should inspire confidence in the rigor of the analysis and provide actionable insights that support important business decisions."""

# Configure the backend for organized storage
def make_backend(runtime):
    """Create a backend with organized paths for analysis work.
    
    This function is called by the Deep Agents framework to create the storage
    backend for the agent. We use a CompositeBackend with StateBackend as the
    default, which stores files in the agent's state (ephemeral within a thread).
    
    The /analysis/ path is explicitly routed to StateBackend to ensure all
    analysis work stays together in an organized directory structure.
    """
    return CompositeBackend(
        default=StateBackend(runtime),
        routes={
            "/analysis/": StateBackend(runtime),  # All analysis work in one place
        }
    )

# Create the complete legal risk analysis agent with all components
legal_risk_agent = create_deep_agent(
    model="claude-sonnet-4-5-20250929",
    system_prompt=main_agent_system_prompt,
    backend=make_backend,
    subagents=[
        document_analyst_subagent,
        deliverable_creator_subagent,
    ],
    tools=[internet_search, web_fetch],  # Main agent has these for its own research
)

# ============================================================================
# USAGE EXAMPLE
# ============================================================================

def run_legal_risk_analysis(data_room_index: str):
    """Run a complete legal risk analysis on a data room.
    
    Args:
        data_room_index: A formatted string containing the Data Room Index with
                        document IDs and summary descriptions for all available
                        documents in the data room.
    
    Returns:
        The final result from the agent including both deliverables.
    """
    # Construct the user message with the data room index
    user_message = f"""Please conduct a comprehensive legal risk analysis of this data room.

{data_room_index}

Create two deliverables:
1. A detailed Legal Risk Analysis Report as a Word document (docx format)
2. An interactive Legal Risk Analysis Dashboard as a web artifact

Focus on identifying critical risks across all categories including contracts, regulatory compliance, litigation exposure, and corporate governance. Provide severity assessments, supporting evidence, and recommendations for each identified risk."""

    # Invoke the agent
    result = legal_risk_agent.invoke({
        "messages": [{"role": "user", "content": user_message}]
    })
    
    return result


# Example Data Room Index
example_data_room_index = """
# Data Room Index

## Corporate Documents
- **DOC-001**: Certificate of Incorporation
  Summary: Delaware corporation formed March 2020. Authorizes 10M common shares and 5M preferred shares. Standard protective provisions for venture-backed startup.

- **DOC-002**: Bylaws (Current)
  Summary: Corporate bylaws establishing board structure, officer roles, shareholder meetings, and standard governance procedures. Includes supermajority requirements for fundamental transactions.

- **DOC-003**: Board Minutes 2023-2024
  Summary: Monthly board meeting minutes for past 18 months. Covers strategic initiatives, financing rounds, major contracts, and key personnel decisions.

## Material Contracts

### Customer Contracts
- **DOC-101**: Master Services Agreement - TechCorp (Customer)
  Summary: $5M annual contract representing 15% of revenue. Three-year term with auto-renewal. Contains termination for convenience clause with 30-day notice.

- **DOC-102**: Enterprise License Agreement - GlobalSoft (Customer)
  Summary: $8M annual contract representing 20% of revenue. Includes unlimited liability indemnification for IP claims and broad license rights.

- **DOC-103**: Framework Agreement - DataSystems Inc (Customer)
  Summary: $10M annual contract representing 25% of revenue. Contains change of control termination right and stringent service level commitments.

### Supplier Contracts
- **DOC-110**: Cloud Infrastructure Agreement - AWS
  Summary: Standard AWS terms with $2M annual commitment. Contains price escalation clauses and data processing addendum for GDPR compliance.

- **DOC-111**: Software License - DatabaseCo
  Summary: Critical database technology license at $500K annually. Perpetual license with maintenance. Contains audit rights and restrictions on competitive uses.

## Regulatory & Compliance

- **DOC-201**: SEC Form 10-K (Most Recent)
  Summary: Annual report for FY2023. Discloses material contracts, risk factors, legal proceedings, and financial statements. Notes pending regulatory inquiry by FTC.

- **DOC-202**: State Business Licenses
  Summary: Collection of business licenses for operations in CA, NY, TX. California license expires in 60 days and renewal application is pending.

- **DOC-203**: Data Privacy Compliance Documentation
  Summary: GDPR and CCPA compliance policies, procedures, and data processing agreements. Last privacy impact assessment completed 18 months ago.

- **DOC-204**: SOC 2 Type II Report
  Summary: Security audit report from 12 months ago. Identified 3 medium-severity control deficiencies around access management and data encryption.

## Intellectual Property

- **DOC-301**: Patent Portfolio Summary
  Summary: 8 issued patents and 5 pending applications covering core technology. All patents assigned to company with confirmation of inventorship.

- **DOC-302**: Trademark Registrations
  Summary: Federal registrations for company name and primary product brands. All registrations current and in good standing.

- **DOC-303**: IP Assignment Agreements (Founders)
  Summary: IP assignment agreements from all three founders. One agreement signed 30 days after incorporation rather than at inception.

- **DOC-304**: Open Source Software Audit
  Summary: Analysis of open source components used in products. Identifies use of GPL-licensed code in proprietary software product.

## Litigation & Disputes

- **DOC-401**: Litigation Log (Current)
  Summary: Two active matters: patent infringement claim by competitor seeking $3M damages (filed 6 months ago, early stages), and employment discrimination complaint by former employee (filed 3 months ago, in discovery).

- **DOC-402**: Settlement Agreement - CustomerCo Dispute
  Summary: 2022 settlement of contract dispute with customer. Company paid $500K and provided extended service credits. Includes mutual non-disparagement and confidentiality.

- **DOC-403**: Demand Letter - Competitor
  Summary: Cease and desist letter from competitor received 2 months ago alleging trademark infringement and unfair competition. No lawsuit filed yet.

## Employment & Benefits

- **DOC-501**: Executive Employment Agreements
  Summary: Employment contracts for CEO, CFO, and CTO. Includes $2M severance for CEO upon change of control, equity acceleration provisions, and 12-month non-compete.

- **DOC-502**: Employee Handbook (Current)
  Summary: Company policies covering employment terms, benefits, conduct standards, and termination procedures. Last updated 2 years ago.

- **DOC-503**: Equity Incentive Plan
  Summary: 2020 Stock Option Plan with 15% of fully-diluted equity reserved. Contains standard anti-dilution and change of control acceleration provisions.

## Financial

- **DOC-601**: Audited Financial Statements (FY2023)
  Summary: Clean audit opinion. Notes going concern uncertainty due to losses and need for additional financing. Discloses $5M line of credit with restrictive covenants.

- **DOC-602**: Management Representation Letter
  Summary: CEO and CFO representations to auditors regarding accuracy of financials, disclosure of liabilities, and absence of fraud.

- **DOC-603**: Cap Table (Current)
  Summary: Capitalization table showing founders with 40%, VCs with 45%, employees with 12%, and 3% reserved for future grants. Includes liquidation preferences totaling 1.5x for preferred shares.
"""

if __name__ == "__main__":
    # Run the analysis with the example data room
    print("Starting Legal Risk Analysis...")
    print("=" * 70)
    
    result = run_legal_risk_analysis(example_data_room_index)
    
    # The result contains all messages including the agent's final response
    final_message = result["messages"][-1]
    print("\n" + "=" * 70)
    print("ANALYSIS COMPLETE")
    print("=" * 70)
    print(final_message.content)
