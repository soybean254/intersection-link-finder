

def get_linksfromfile():
    with open('Ссылки1.txt', 'r', encoding="utf8") as file1:
        links1 = [line.strip() for line in file1 if line.strip()]
    

    with open("Ссылки2.txt", 'r', encoding="utf8") as file2:
        links2 = [line.strip() for line in file2 if line.strip()]

    normlinks1 = {link.replace('!', ''): link for link in links1}
    normlinks2 = {link.replace('!', ''): link for link in links2}

    all_links = links1 + links2

    matchlinks = set(normlinks1.keys()) & set(normlinks2.keys())

    matching_links = []
    unmatching_links = [] 

    for link in all_links:
        prov_link = link.replace('!', '')
        if prov_link in matchlinks:
            matching_links.append(link)
        else:
            unmatching_links.append(link)

    with open("Несовпадаюзие ссылки.txt", 'w', encoding="utf8") as file:
        file.write("\n".join(unmatching_links))

    with open("Cовпадаюзие ссылки.txt", 'w', encoding="utf8") as file:
        file.write("\n".join(matching_links))

if __name__ == "__main__":
    get_linksfromfile()