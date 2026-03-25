def analyze_log(file):
    try:
        with open(file, "r") as f:
            lines = f.readlines()

        error_count = 0
        warning_count = 0

        for line in lines:
            if "error" in line.lower():
                error_count += 1
            if "warning" in line.lower():
                warning_count += 1

        print("\n===== LOG ANALYSIS =====")
        print("Total lines:", len(lines))
        print("Errors:", error_count)
        print("Warnings:", warning_count)

    except:
        print("Error reading file")