from src.inspect_tools import inspect_api_connection, inspect_sca, inspect_jobs

if __name__ == "__main__":
    ### Uncomment one at a time while testing.

    # inspect_api_connection()

    # inspect_sca("data/incoming/all-sca-mu.csv")

    inspect_jobs()

    print("SCA Conversion Analytics project initialized.")