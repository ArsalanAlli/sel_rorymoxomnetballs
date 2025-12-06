from to_excel import save_to_excel as se


def player_stats(data, team_name):
    player_stats_class = data
    team_name = team_name
    total_players = len(player_stats_class.xpath('.//div[contains(@class,"player__info")]/a/text()'))
    # print(f"Total Players in Team {team_name} :", total_players)

    for i in range(total_players):
        player_final_stats = []
        p_stats = {
            "Team": team_name,
            "Player Name": player_stats_class.xpath('.//div[contains(@class,"player__info")]/a/text()')[i].strip(),
            "Position": player_stats_class.xpath(
                './/div[contains(@class,"player__info")]/parent::td/following-sibling::*[1]/text()')[i].strip(),
            "G": player_stats_class.xpath('.//td[@class = "data-g ta-centre"]/text()')[i].strip(),
            "M": player_stats_class.xpath('.//td[@class = "data-m ta-centre"]/text()')[i].strip(),
            "%": player_stats_class.xpath('.//td[@class= "data-percent ta-centre"]/text()')[i].strip(),
            "F": player_stats_class.xpath('.//td[@class = "data-f ta-centre"]/text()')[i].strip(),
            "CPR": player_stats_class.xpath('.//td[@class = "data-cpr ta-centre"]/text()')[i].strip(),
            "R": player_stats_class.xpath('.//td[@class = "data-dr ta-centre"]/text()')[i].strip(),
            "P": player_stats_class.xpath('.//td[@class = "data-p ta-centre"]/text()')[i].strip(),
            "I": player_stats_class.xpath('.//td[@class = "data-i ta-centre"]/text()')[i].strip(),
            "D": player_stats_class.xpath('.//td[@class = "data-d ta-centre"]/text()')[i].strip(),
            "PU": player_stats_class.xpath('.//td[@class = "data-pu ta-centre"]/text()')[i].strip(),
            "GN": player_stats_class.xpath('.//td[@class = "data-t ta-centre"]/text()')[i].strip(),
            "UE": player_stats_class.xpath('.//td[@class = "data-ue ta-centre"]/text()')[i].strip(),
            "GM": player_stats_class.xpath('.//td[@class = "data-caution ta-centre"]/text()')[i].strip(),

        }
        player_final_stats.append(p_stats)
        se(player_final_stats)


def total_stats(data, team_name):
    total_class = data
    team_name = team_name
    total_team_stats = []
    t_stats = {
        "Team": team_name,
        "Player Name": "Total",
        "Position": " ",
        "G": total_class.xpath('.//td[@class = "data-g ta-centre"]/text()')[0].strip(),
        "M": total_class.xpath('.//td[@class = "data-m ta-centre"]/text()')[0].strip(),
        "%": total_class.xpath('.//td[@class= "data-percent ta-centre"]/text()')[0].strip(),
        "F": total_class.xpath('.//td[@class = "data-f ta-centre"]/text()')[0].strip(),
        "CPR": total_class.xpath('.//td[@class = "data-cpr ta-centre"]/text()')[0].strip(),
        "R": total_class.xpath('.//td[@class = "data-dr ta-centre"]/text()')[0].strip(),
        "P": total_class.xpath('.//td[@class = "data-p ta-centre"]/text()')[0].strip(),
        "I": total_class.xpath('.//td[@class = "data-i ta-centre"]/text()')[0].strip(),
        "D": total_class.xpath('.//td[@class = "data-d ta-centre"]/text()')[0].strip(),
        "PU": total_class.xpath('.//td[@class = "data-pu ta-centre"]/text()')[0].strip(),
        "GN": total_class.xpath('.//td[@class = "data-t ta-centre"]/text()')[0].strip(),
        "UE": total_class.xpath('.//td[@class = "data-ue ta-centre"]/text()')[0].strip(),
        "GM": total_class.xpath('.//td[@class = "data-caution ta-centre"]/text()')[0].strip(),

    }
    total_team_stats.append(t_stats)
    se(total_team_stats)
