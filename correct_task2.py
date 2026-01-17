from email_validator import validate_email,EmailNotValidError

def count_valid_emails(emails: list[str])-> int:
    """
    Docstring for count_valid_emails
    
    :param emails: List of email address strings
    :type emails: list[str]
    :return: Number of valid emails
    :rtype: int
    """
    count = 0

    for email in emails:
        try:
            validate_email(email)
            count += 1
        except EmailNotValidError:
            continue  

    return count