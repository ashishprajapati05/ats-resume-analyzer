def count_projects(text):
    project_keywords = ["project", "developed", "built", "implemented"]
    count = 0

    for word in project_keywords:
        if word in text:
            count += 1

    return count
