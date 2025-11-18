"""
Example Usage of Data Room Indexer

This script demonstrates various ways to use the data room indexing system
for different scenarios. You can adapt these examples to your specific needs.
"""

import os
from data_room_indexer import DataRoomIndexer, DocumentAnalysis
from pathlib import Path


def example_basic_usage():
    """Most straightforward usage: process a folder and get the index."""
    
    # Initialize the indexer with your credentials
    indexer = DataRoomIndexer(
        google_credentials_path="./credentials/google-service-account.json",
        working_dir="./processing"
    )
    
    # Process a Google Drive folder
    # You can find the folder ID in the URL when viewing the folder
    folder_id = "your_folder_id_here"
    
    # Build the index - this returns both the text and structured data
    index_text, document_analyses = indexer.build_data_room_index(
        folder_id=folder_id,
        output_path="./my_data_room_index.txt"
    )
    
    print(f"Processed {len(document_analyses)} documents")
    print("\nIndex preview:")
    print(index_text[:500])


def example_custom_configuration():
    """Use custom settings for image quality and parallel processing."""
    
    # You can customize DPI and concurrency to balance quality vs speed
    indexer = DataRoomIndexer(
        google_credentials_path="./credentials/google-service-account.json",
        working_dir="./processing",
        dpi=150,        # Lower DPI for faster processing (less quality)
        max_workers=10  # More parallel workers for faster throughput
    )
    
    folder_id = "your_folder_id_here"
    index_text, _ = indexer.build_data_room_index(folder_id)


def example_analyze_results():
    """Access and analyze the structured document analyses."""
    
    indexer = DataRoomIndexer(
        google_credentials_path="./credentials/google-service-account.json"
    )
    
    folder_id = "your_folder_id_here"
    _, document_analyses = indexer.build_data_room_index(folder_id)
    
    # Analyze the results
    total_pages = sum(doc.total_pages for doc in document_analyses)
    
    print(f"Total documents: {len(document_analyses)}")
    print(f"Total pages: {total_pages}")
    print(f"Average pages per document: {total_pages / len(document_analyses):.1f}")
    
    # Group by category
    by_category = {}
    for doc in document_analyses:
        by_category.setdefault(doc.category, []).append(doc)
    
    print("\nDocuments by category:")
    for category, docs in sorted(by_category.items()):
        print(f"  {category}: {len(docs)} documents")
    
    # Find longest documents
    longest = sorted(document_analyses, key=lambda d: d.total_pages, reverse=True)[:5]
    print("\nLongest documents:")
    for doc in longest:
        print(f"  {doc.file_name}: {doc.total_pages} pages")


def example_integrate_with_legal_agent():
    """Show how to integrate with your legal analysis agent."""
    
    from legal_risk_analysis_agent import run_legal_risk_analysis
    
    # Build the index
    indexer = DataRoomIndexer(
        google_credentials_path="./credentials/google-service-account.json"
    )
    
    folder_id = "your_folder_id_here"
    index_text, _ = indexer.build_data_room_index(folder_id)
    
    # Now use the index with your legal analysis agent
    print("Running legal risk analysis...")
    result = run_legal_risk_analysis(index_text)
    
    # The agent will analyze the data room and produce deliverables
    print("Analysis complete!")


def example_incremental_processing():
    """Process new documents without reprocessing everything."""
    
    # This example shows how you might implement incremental updates
    # by tracking which documents have been processed
    
    indexer = DataRoomIndexer(
        google_credentials_path="./credentials/google-service-account.json"
    )
    
    folder_id = "your_folder_id_here"
    
    # Keep track of processed documents
    processed_file = Path("./processed_documents.txt")
    if processed_file.exists():
        with open(processed_file) as f:
            processed_ids = set(line.strip() for line in f)
    else:
        processed_ids = set()
    
    # Get all files in the folder
    files = indexer.drive_client.list_folder_contents(folder_id)
    
    # Filter to new files only
    new_files = [f for f in files if f['id'] not in processed_ids]
    
    print(f"Found {len(new_files)} new documents to process")
    
    # Process only new files
    new_analyses = []
    for file_info in new_files:
        analysis = indexer.process_document(
            file_info['id'],
            file_info['name'],
            file_info['mimeType']
        )
        if analysis:
            new_analyses.append(analysis)
            processed_ids.add(file_info['id'])
    
    # Update the processed list
    with open(processed_file, 'w') as f:
        for doc_id in processed_ids:
            f.write(f"{doc_id}\n")
    
    print(f"Processed {len(new_analyses)} new documents")


def example_error_recovery():
    """Handle errors gracefully and resume processing."""
    
    indexer = DataRoomIndexer(
        google_credentials_path="./credentials/google-service-account.json"
    )
    
    folder_id = "your_folder_id_here"
    
    try:
        index_text, analyses = indexer.build_data_room_index(folder_id)
        
        # Check if any documents failed
        failed = [doc for doc in analyses if "Error" in doc.document_summary]
        
        if failed:
            print(f"Warning: {len(failed)} documents had errors:")
            for doc in failed:
                print(f"  - {doc.file_name}")
        
    except Exception as e:
        print(f"Indexing failed: {e}")
        # You might want to retry or handle specific error types


if __name__ == "__main__":
    # Run the basic example
    print("="*70)
    print("BASIC USAGE EXAMPLE")
    print("="*70)
    
    # Uncomment the example you want to run:
    # example_basic_usage()
    # example_custom_configuration()
    # example_analyze_results()
    # example_integrate_with_legal_agent()
    # example_incremental_processing()
    # example_error_recovery()
    
    print("\nSee example_usage.py for more usage patterns")
