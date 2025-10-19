# =============================================================================
# STANDALONE SCRIPT: arXiv PDF DOWNLOADER (FIXED - Multi-Strategy)
# =============================================================================
# This script uses multiple search strategies to bypass arXiv API pagination
# limits and download a large number of academic papers as PDFs.
#
# Usage:
#   python src/download_arxiv_pdfs.py
# =============================================================================

import os
import re
import time
from arxiv import Search, SortCriterion, Result, Client
from concurrent.futures import ThreadPoolExecutor, as_completed
from tqdm import tqdm
from datetime import datetime, timedelta
from config import BASE_DIR

# --- Configuration ---
NUM_PDFS_TO_DOWNLOAD = 5000
OUTPUT_DIR = os.path.join(BASE_DIR, 'data', 'arxiv_pdfs')

# Base categories to search
BASE_QUERIES = [
    'cat:cs.CV',          # Computer Vision
    'cat:cs.LG',          # Machine Learning
    'cat:stat.ML',        # Statistics Machine Learning
    'cat:physics.astro-ph', # Astrophysics
    'cat:econ.GN',        # General Economics
    'cat:math.AP'         # Analysis of PDEs
]

MAX_WORKERS = 3  # Conservative: fewer concurrent downloads

def sanitize_filename(title, entry_id):
    """Creates a safe and unique filename from a paper title and its ID."""
    safe_title = re.sub(r'[^\w\s-]', '', title).strip().replace(' ', '_')
    safe_id = entry_id.split('/')[-1].split('v')[0]
    return f"{safe_title[:100]}_{safe_id}"

def download_paper(result: Result):
    """
    Worker function to download a single paper.
    Returns the filename if successful, None otherwise.
    """
    try:
        filename = sanitize_filename(result.title, result.entry_id) + ".pdf"
        result.download_pdf(dirpath=OUTPUT_DIR, filename=filename)
        return filename
    except Exception as e:
        return None

def generate_date_range_queries(base_query, months_back=12):
    """
    Generate multiple queries for different date ranges to bypass pagination limits.
    arXiv API has issues paginating beyond ~1000 results, so we query by date ranges.
    """
    queries = []
    today = datetime.now()
    
    for i in range(months_back):
        # Create date range for each month
        end_date = today - timedelta(days=30 * i)
        start_date = end_date - timedelta(days=30)
        
        # arXiv uses YYYYMMDDHHMM format
        date_query = f"{base_query} AND submittedDate:[{start_date.strftime('%Y%m%d')}000000 TO {end_date.strftime('%Y%m%d')}235959]"
        queries.append(date_query)
    
    return queries

def fetch_papers(query, max_papers=500, client=None):
    """
    Fetch papers for a single query.
    Yields Result objects as they're retrieved.
    """
    if client is None:
        client = Client(page_size=100, delay_seconds=2.0, num_retries=3)
    
    try:
        search = Search(
            query=query,
            max_results=max_papers,
            sort_by=SortCriterion.SubmittedDate
        )
        
        count = 0
        for result in client.results(search):
            yield result
            count += 1
            if count >= max_papers:
                break
                
    except Exception as e:
        # Silently continue on errors
        pass

def main():
    """Main function to orchestrate the search and download process."""
    print("="*70)
    print("arXiv PDF Dataset Downloader (Multi-Strategy)")
    print("="*70)

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    # Check existing files
    try:
        existing_files = len([f for f in os.listdir(OUTPUT_DIR) if f.endswith('.pdf')])
        if existing_files >= NUM_PDFS_TO_DOWNLOAD:
            print(f"✅ Found {existing_files} existing PDFs. No new downloads needed.")
            return
    except FileNotFoundError:
        pass

    print(f"Target: Download {NUM_PDFS_TO_DOWNLOAD} PDFs to '{OUTPUT_DIR}'")
    print(f"Strategy: Querying by date ranges to bypass pagination limits\n")

    # Generate all queries: each base category × multiple date ranges
    all_queries = []
    for base_query in BASE_QUERIES:
        date_queries = generate_date_range_queries(base_query, months_back=6)
        all_queries.extend(date_queries)

    print(f"Generated {len(all_queries)} total queries ({len(BASE_QUERIES)} categories × date ranges)")
    print(f"Fetching up to {NUM_PDFS_TO_DOWNLOAD // len(all_queries) * 2} papers per query...\n")

    # Fetch papers and deduplicate by entry_id
    seen_ids = set()
    all_results = []
    
    client = Client(page_size=100, delay_seconds=1.0, num_retries=2)
    
    for i, query in enumerate(all_queries):
        if len(all_results) >= NUM_PDFS_TO_DOWNLOAD * 1.3:  # Fetch ~30% extra for deduplication
            break
        
        try:
            papers_from_query = 0
            for result in fetch_papers(query, max_papers=250, client=client):
                # Deduplicate
                if result.entry_id not in seen_ids:
                    seen_ids.add(result.entry_id)
                    all_results.append(result)
                    papers_from_query += 1
                
                if len(all_results) >= NUM_PDFS_TO_DOWNLOAD * 1.3:
                    break
            
            # Progress indicator
            if papers_from_query > 0:
                print(f"  [{i+1}/{len(all_queries)}] Retrieved {papers_from_query} new papers (total: {len(all_results)})")
        
        except Exception as e:
            pass
        
        # Respectful delay
        time.sleep(1)

    if not all_results:
        print("❌ No papers could be retrieved. Check your internet connection and arXiv API status.")
        return

    results_to_download = all_results[:NUM_PDFS_TO_DOWNLOAD]
    print(f"\n{'='*70}")
    print(f"Fetched {len(all_results)} total unique papers. Downloading {len(results_to_download)}...\n")

    # Download with progress tracking
    success_count = 0
    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
        future_to_result = {executor.submit(download_paper, result): result for result in results_to_download}
        
        for future in tqdm(as_completed(future_to_result), total=len(results_to_download), desc="Downloading PDFs"):
            if future.result():
                success_count += 1
    
    # Final report
    final_count = len([f for f in os.listdir(OUTPUT_DIR) if f.endswith('.pdf')])
    
    print("\n" + "="*70)
    print("✅ Download Complete!")
    print(f"  - Successfully downloaded in this run: {success_count} / {len(results_to_download)}")
    print(f"  - Total PDFs in '{OUTPUT_DIR}': {final_count}")
    print("="*70)


if __name__ == '__main__':
    main()
