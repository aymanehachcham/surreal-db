import pandas as pd

def update_esrs_csv():
    """Update the 2020_esrs_companies_final.csv file with tickers and standardized company names."""
    
    # Load the ESRS CSV file
    esrs_df = pd.read_csv("2020_esrs_companies_final.csv")
    
    # Define mapping from current company names to standardized names and tickers
    company_mapping = {
        "3M Company": {"standardized_name": "3M CO", "ticker": "MMM"},
        "Accenture": {"standardized_name": "ACCENTURE PLC", "ticker": "ACN"},
        "Adobe Inc.": {"standardized_name": "ADOBE INC", "ticker": "ADBE"},
        "Amazon.com, Inc.": {"standardized_name": "AMAZON.COM INC", "ticker": "AMZN"},
        "AstraZeneca": {"standardized_name": "ASTRAZENECA PLC", "ticker": "AZN"},
        "Chevron Corporation": {"standardized_name": "CHEVRON CORP", "ticker": "CVX"},
        "The Coca-Cola Company": {"standardized_name": "COCA-COLA CO", "ticker": "KO"},
        "Colgate-Palmolive Company": {"standardized_name": "COLGATE-PALMOLIVE CO", "ticker": "CL"},
        "Peabody Energy": {"standardized_name": "PEABODY ENERGY CORP", "ticker": "BTU"},
        "Volkswagen AG": {"standardized_name": "VOLKSWAGEN AG", "ticker": "N/A"}  # Not found in master dataset
    }
    
    print("Original ESRS CSV structure:")
    print(f"Columns: {list(esrs_df.columns)}")
    print(f"Shape: {esrs_df.shape}")
    print("\nOriginal company names:")
    for i, company in enumerate(esrs_df['CompanyName'], 1):
        print(f"{i}. {company}")
    
    # Remove LEI column if it exists
    if 'LEI' in esrs_df.columns:
        esrs_df = esrs_df.drop('LEI', axis=1)
        print("\n✓ Removed LEI column")
    
    # Add Ticker column as the second column (after CompanyName)
    ticker_values = []
    standardized_names = []
    
    for company_name in esrs_df['CompanyName']:
        if company_name in company_mapping:
            ticker_values.append(company_mapping[company_name]["ticker"])
            standardized_names.append(company_mapping[company_name]["standardized_name"])
        else:
            ticker_values.append("UNKNOWN")
            standardized_names.append(company_name)
    
    # Update company names to standardized names
    esrs_df['CompanyName'] = standardized_names
    
    # Insert Ticker column as the second column
    esrs_df.insert(1, 'Ticker', ticker_values)
    
    print("\n✓ Added Ticker column")
    print("✓ Updated company names to standardized format")
    
    print("\nUpdated ESRS CSV structure:")
    print(f"Columns: {list(esrs_df.columns)}")
    print(f"Shape: {esrs_df.shape}")
    
    print("\nUpdated company names and tickers:")
    for i, (company, ticker) in enumerate(zip(esrs_df['CompanyName'], esrs_df['Ticker']), 1):
        print(f"{i}. {company} ({ticker})")
    
    # Save the updated CSV
    output_file = "2020_esrs_companies_final_updated.csv"
    esrs_df.to_csv(output_file, index=False)
    
    print(f"\n✓ Updated CSV saved as: {output_file}")
    
    # Also update the original file
    esrs_df.to_csv("2020_esrs_companies_final.csv", index=False)
    print(f"✓ Original file updated: 2020_esrs_companies_final.csv")
    
    # Show sample of the updated data
    print("\nSample of updated data:")
    print(esrs_df[['CompanyName', 'Ticker']].head(10))
    
    return esrs_df

if __name__ == "__main__":
    updated_df = update_esrs_csv() 