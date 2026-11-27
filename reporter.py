def display_preview(planned_moves):

    print("\n========== ORGANIZATION PREVIEW ==========\n")

    if not planned_moves:
        print("No files found to organize.")
        return

    for move in planned_moves:

        print(f"Category: {move['category']}")
        print(f"From:     {move['source']}")
        print(f"To:       {move['destination']}")
        print("-" * 45)

    print(f"\nTotal files to organize: {len(planned_moves)}")


def display_results(results):

    print("\n========== ORGANIZATION RESULTS ==========\n")

    print(f"Successfully moved: {results['moved']}")
    print(f"Failed movements:  {results['failed']}")

    if results["errors"]:

        print("\nErrors encountered:")

        for error in results["errors"]:

            print(f"\nFile: {error['file']}")
            print(f"Reason: {error['error']}")

    print("\nOrganization process completed.")