import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def clean_agri_data(file_path):
    try:
        # Taking the file path as input and reading
        df_raw = pd.read_csv(file_path, header=None, skiprows=9)
    
        header_idx = 0
        for i in range(len(df_raw)):
            if '2022' in df_raw.iloc[i].values.astype(str):
                header_idx = i
                break

        df = pd.read_csv(file_path, skiprows=9 + header_idx + 1, names=df_raw.iloc[header_idx])
        df.columns = [str(c).strip() for c in df.columns] # cleaning the col names 

        df = df.head(15) # crop rows
    
        df = df.rename(columns={df.columns[0]: "crop_type"})

        # Removing footnote numbers from crop names 
        df['crop_type'] = df['crop_type'].str.replace(r'\d+', '', regex=True).str.strip()

        # Processing the years
        years_to_find = ["2022", "2023", "2024", "2025", "2026"]

        found_years = []
        for year in years_to_find:
            if year in df.columns:
                # Cleaning 'r' and ',' then convert
                df[year] = df[year].astype(str).str.replace('r', '').str.replace(',', '')
                df[year] = pd.to_numeric(df[year], errors='coerce')
                found_years.append(year)
        
        if not found_years:
            raise KeyError(f"Could not find year columns. Columns found: {df.columns[:5]}")
        
        # converting years
        df_melted = df.melt(id_vars=["crop_type"], value_vars=found_years, var_name="year", value_name="seeded_area_acres")

        return df_melted
    except Exception as e:
        print(f"Error during processing: {e}")
        return None
    

def generate_chart(df):
    if df is None: return

    sns.set_theme(style="whitegrid")
    plt.figure(figsize=(12, 6))
    
    # the line plot
    main_crops = ['Barley', 'Canola (rapeseed)', 'Wheat, all', 'Soybeans']
    filtered_df = df[df['crop_type'].isin(main_crops)]
    
    plot = sns.lineplot(data=filtered_df, x='year', y='seeded_area_acres', hue='crop_type', marker='o')
    
    plt.title('Agricultural Production Trends (StatCan Data)', fontsize=15)
    plt.ylabel('Seeded Area (Acres)')
    plt.xlabel('Year')
    plt.legend(title='Crop Type', bbox_to_anchor=(1.05, 1), loc='upper left')
    
    plt.tight_layout()
    plt.savefig("crop_trends_dashboard.png")
    print("dashboard generated.")
    


cleaned_df = clean_agri_data("./raw data/raw_agri_data.csv")

if cleaned_df is not None:
    cleaned_df.to_csv("cleaned_agri_data.csv", index=False)
    print("Cleaning complete.")
    print(cleaned_df.head())
    generate_chart(cleaned_df)
else:
    print("Pipeline failed. Error found.")

