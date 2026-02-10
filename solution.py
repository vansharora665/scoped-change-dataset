def scoped_changes(before: list[str], after: list[str], ignore: list[str]) -> list[str]:
    # Convert before list to a set for efficient lookup
    before_set = set(before)

    # Use a set to deduplicate qualifying paths
    result = set()

    for path in after:
        # Skip files that already existed
        if path in before_set:
            continue

        # Skip ignored prefixes
        ignored = False
        for prefix in ignore:
            if path.startswith(prefix):
                ignored = True
                break

        if ignored:
            continue

        result.add(path)

    # Return sorted list as required
    return sorted(result)
