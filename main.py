import pandas as pd
import os
from typing import List, Dict

def get_companies_from_analysis_folder(folder_path: str) -> List[str]:
    """Extract company names from the analysis_results_2020 folder."""
    companies = []
    if os.path.exists(folder_path):
        for filename in os.listdir(folder_path):
            if filename.endswith('.json'):
                company_name = filename.replace('.json', '')
                companies.append(company_name)
    return sorted(companies)

def load_master_dataset(filepath: str) -> pd.DataFrame:
    """Load the master table dataset."""
    return pd.read_csv(filepath)

def find_matching_companies(master_df: pd.DataFrame, analysis_companies: List[str]) -> Dict:
    """Find matching companies in the master dataset."""
    matches = {}
    
    # Define mapping between analysis folder names and master dataset company names
    company_mapping = {
        '3m': '3M CO',
        'accenture': 'ACCENTURE PLC',
        'adobe': 'ADOBE INC',
        'amazon': 'AMAZON.COM INC',
        'astrazeneca': 'ASTRAZENECA PLC',
        'chevron': 'CHEVRON CORP',
        'coca': 'COCA-COLA CO',
        'colgate': 'COLGATE-PALMOLIVE CO',
        'peabody': 'PEABODY ENERGY CORP',
        'volkswagen': None  # Not found in master dataset
    }
    
    for analysis_company in analysis_companies:
        master_company_name = company_mapping.get(analysis_company.lower())
        if master_company_name:
            # Find rows for this company
            company_rows = master_df[master_df['conm'] == master_company_name]
            if not company_rows.empty:
                matches[analysis_company] = {
                    'master_name': master_company_name,
                    'gvkey': company_rows.iloc[0]['GVKEY'],
                    'ticker': company_rows.iloc[0]['tic'],
                    'rows': company_rows
                }
            else:
                matches[analysis_company] = None
        else:
            matches[analysis_company] = None
    
    return matches

def main():
    print("=== Company Analysis Report ===\n")
    
    # Get companies from analysis folder
    analysis_folder = "analysis_resutls_2020"
    analysis_companies = get_companies_from_analysis_folder(analysis_folder)
    
    print("Companies found in analysis_results_2020 folder:")
    for i, company in enumerate(analysis_companies, 1):
        print(f"{i}. {company}")
    print(f"\nTotal companies in analysis folder: {len(analysis_companies)}\n")
    
    # Load master dataset
    master_df = load_master_dataset("master_table_dataset.csv")
    print(f"Master dataset loaded with {len(master_df)} rows\n")
    
    # Find matches
    matches = find_matching_companies(master_df, analysis_companies)
    
    print("=== MATCHING RESULTS ===\n")
    
    found_companies = []
    not_found_companies = []
    
    for company, match_data in matches.items():
        if match_data is not None:
            found_companies.append((company, match_data))
            print(f"✓ {company.upper()}")
            print(f"  Master Dataset Name: {match_data['master_name']}")
            print(f"  GVKEY: {match_data['gvkey']}")
            print(f"  Ticker: {match_data['ticker']}")
            print(f"  Number of rows: {len(match_data['rows'])}")
            print(f"  Years covered: {match_data['rows']['fyear'].min()} - {match_data['rows']['fyear'].max()}")
            print()
        else:
            not_found_companies.append(company)
            print(f"✗ {company.upper()} - NOT FOUND in master dataset")
            print()
    
    print("=== SUMMARY ===")
    print(f"Companies found in master dataset: {len(found_companies)}")
    print(f"Companies not found: {len(not_found_companies)}")
    
    if not_found_companies:
        print(f"Not found: {', '.join(not_found_companies)}")
    
    print("\n=== EXTRACTED ROWS ===\n")
    
    # Create a consolidated dataframe with all matching rows
    all_extracted_rows = []
    for company, match_data in found_companies:
        company_rows = match_data['rows'].copy()
        company_rows['analysis_company'] = company
        all_extracted_rows.append(company_rows)
    
    if all_extracted_rows:
        consolidated_df = pd.concat(all_extracted_rows, ignore_index=True)
        
        # Save extracted rows to CSV
        output_file = "extracted_company_rows.csv"
        consolidated_df.to_csv(output_file, index=False)
        print(f"All extracted rows saved to: {output_file}")
        print(f"Total extracted rows: {len(consolidated_df)}")
        
        # Display sample of extracted data
        print("\nSample of extracted data:")
        print(consolidated_df[['analysis_company', 'GVKEY', 'fyear', 'tic', 'conm']].head(10))
        
        # Group by company for summary
        print("\nRows per company:")
        company_counts = consolidated_df.groupby('analysis_company').size()
        for company, count in company_counts.items():
            print(f"  {company}: {count} rows")

if __name__ == "__main__":
    main()
