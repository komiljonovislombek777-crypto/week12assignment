def analyze_campaigns(filename):
    platform_totals = {}
    cancel_campaigns = []

    with open(filename, "r") as f:
        for line in f:
            try:
                parts = line.strip().split(",")

                campaign_name = parts[0]
                platform = parts[1]
                clicks = int(parts[2])
                shares = int(parts[3])

                interactions = clicks + shares

                if platform in platform_totals:
                    platform_totals[platform] += interactions
                else:
                    platform_totals[platform] = interactions

                if interactions < 1000:
                    cancel_campaigns.append((campaign_name, interactions))

            except (ValueError, IndexError):
                continue  

    return platform_totals, cancel_campaigns


def save_marketing_report(platform_totals, cancel_campaigns):
    with open("marketing_summary.txt", "w") as file:
        file.write("PLATFORM TRAFFIC VOLUME\n")
        file.write("-----------------------\n")

        for platform, total in platform_totals.items():
            file.write(f"{platform}: {total}\n")

        file.write("\n")
        file.write("CANCEL CAMPAIGNS (< 1000 actions)\n")
        file.write("---------------------------------\n")

        for campaign, interactions in cancel_campaigns:
            file.write(f"{campaign} ({interactions} actions)\n")


platform_totals, cancel_campaigns = analyze_campaigns("campaign_data.txt")
save_marketing_report(platform_totals, cancel_campaigns)

