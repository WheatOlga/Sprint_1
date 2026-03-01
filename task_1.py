full_time = '1h 45m,360s,25m,30m 120s,2h 60s'
lst_time = full_time.split(',')

total_minute = 0

for time_value in lst_time:
    for p in time_value.split():
        if 'h' in p:
            total_minute += int(p.replace('h', '')) * 60
        elif 'm' in p:
            total_minute += int(p.replace('m', ''))
        elif 's' in p:
            total_minute += int(p.replace('s', '')) // 60

print(f'Общее количество минут: {total_minute}')