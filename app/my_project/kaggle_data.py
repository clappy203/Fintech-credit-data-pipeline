from kaggle.api.kaggle_api_extended import KaggleApi

def list_and_select_dataset(search_term: str):
    api = KaggleApi()
    api.authenticate()

    # Search datasets
    datasets = api.dataset_list(search=search_term)

    if not datasets:
        print("No datasets found.")
        return

    # Display options
    print("\nAvailable datasets:")
    for idx, dataset in enumerate(datasets):
        print(f"{idx + 1}. {dataset.ref}")

    # User selects a dataset
    choice = input("\nEnter the number of the dataset to download: ")
    try:
        index = int(choice) - 1
        selected_ref = datasets[index].ref
    except (IndexError, ValueError):
        print("Invalid selection.")
        return

    # Download selected dataset
    destination = "downloaded_dataset"
    print(f"\nDownloading {selected_ref}...")
    api.dataset_download_files(selected_ref, path=destination, unzip=True)
    print(f"Download complete! Files saved in '{destination}/'.")


