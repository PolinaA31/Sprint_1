time_values = '1h 45m,360s,25m,30m 120s,2h 60s'

total_minutes = 0

for value in time_values.split(','):

    if 'h' in value:
        hours = value.split('h')[0].replace(' ', '')
        total_minutes += int(hours) * 60
        value = value.replace(hours + 'h', '')

    if 'm' in value:
        minutes = value.split('m')[0].replace(' ', '')
        total_minutes += int(minutes)
        value = value.replace(minutes + 'm', '')

    if 's' in value:
        seconds = value.split('s')[0].replace(' ', '')
        total_minutes += int(seconds) // 60

print(total_minutes)
