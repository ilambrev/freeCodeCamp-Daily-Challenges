def get_open_issues(issues, prs):
    prs_copy = [p for p in prs]
    open_issues = []

    for issue in issues:
        is_closed = False
        pr_to_delete = -1

        for pr in prs_copy:
            if issue != pr:
                str_issue = str(issue)
                str_pr = str(pr)

                if len(str_issue) < len(str_pr):
                    str_issue = "0" * (len(str_pr) - len(str_issue)) + str_issue

                if len(str_issue) > len(str_pr):
                    str_pr = "0" * (len(str_issue) - len(str_pr)) + str_pr

                str_issue = "".join(sorted(str_issue))
                str_pr = "".join(sorted(str_pr))

                if str_issue == str_pr:
                    is_closed = True
                    pr_to_delete = pr
                    break

        if not is_closed:
            open_issues.append(issue)

        if pr_to_delete > -1:
            prs_copy.remove(pr_to_delete)

    return open_issues

# print(get_open_issues([123, 234], [231]))
# print(get_open_issues([123, 345, 16], [345, 231]))
# print(get_open_issues([456, 332, 12, 15], [201, 945, 180]))
# print(get_open_issues([12, 115, 296, 170, 24], [17, 18, 19, 20, 21]))
# print(get_open_issues([19, 95, 422, 395, 754, 102, 296, 709, 237, 4400, 1802], [395, 440, 9001, 95, 242, 21, 287, 169, 14]))