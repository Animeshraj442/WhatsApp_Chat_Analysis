import re
import pandas as pd
from datetime import datetime


def parse_whatsapp_dates(date_series):
    parsed_dates = []
    formats = [
        "%m/%d/%y, %H:%M -",  # 3/31/25, 15:08 -
        "%d/%m/%y, %H:%M -",  # 31/3/25, 15:08 -
        "%m/%d/%Y, %H:%M -",  # 3/31/2025, 15:08 -
        "%d/%m/%Y, %H:%M -",  # 31/3/2025, 15:08 -
        "%m/%d/%y, %I:%M %p -",  # 3/31/25, 3:08 PM -
        "%d/%m/%y, %I:%M %p -",  # 31/3/25, 3:08 PM -
    ]

    for d in date_series:
        parsed = None
        for fmt in formats:
            try:
                parsed = datetime.strptime(d.strip(), fmt)
                break
            except ValueError:
                continue
        parsed_dates.append(parsed)
    return pd.to_datetime(parsed_dates, errors='coerce')

def preprocess(data):
    pattern = r'\d{1,2}/\d{1,2}/\d{2,4},\s\d{1,2}:\d{2}\s-\s'
    messages = re.split(pattern, data)[1:]
    dates = re.findall(pattern, data)
    df = pd.DataFrame({'user_message': messages, 'message_date': dates})
    # convert message_date type
    df['date'] = parse_whatsapp_dates(df['message_date'])
    df.drop(columns='message_date', inplace=True)

    # separate users and messages
    users = []
    messages = []
    for message in df['user_message']:
        entry = re.split(r'([\w\W]+?):\s', message)
        if entry[1:]:  # user name
            users.append(entry[1])
            messages.append(entry[2])
        else:
            users.append('group_notification')
            messages.append(entry[0])
    df['user'] = users
    df['message'] = messages
    df.drop(columns=['user_message'], inplace=True)

    df['only_date'] = df['date'].dt.date
    df['year'] = df['date'].dt.year
    df['month_num'] = df['date'].dt.month
    df['month'] = df['date'].dt.month_name()
    df['day'] = df['date'].dt.day
    df['day_name'] = df['date'].dt.day_name()
    df['hour'] = df['date'].dt.hour
    df['minute'] = df['date'].dt.minute

    period = []
    for hour in df[['day_name','hour']]['hour']:
        if hour == 23:
            period.append(str(hour) + "-" + str('00'))
        elif hour == 0:
            period.append(str('00') + "-" + str(hour + 1))
        else:
            period.append(str(hour) + "-" + str(hour + 1))

    df['period'] = period

    return df