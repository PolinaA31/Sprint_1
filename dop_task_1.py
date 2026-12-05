types = {
    1: 'Блокирующий',
    2: 'Критический',
    3: 'Значительный',
    4: 'Незначительный',
    5: 'Тривиальный'
} 
tickets = {
    1: ['API_45', 'API_76', 'E2E_4'],
    2: ['UI_19', 'API_65', 'API_76', 'E2E_45'],
    3: ['E2E_45', 'API_45', 'E2E_2'],
    4: ['E2E_9', 'API_76'],
    5: ['E2E_2', 'API_61']
} 
def delite_duplicate(ticket_list,used_tickets):
    unique_tickets = []
    for ticket in ticket_list:
        if ticket not in used_tickets:
            unique_tickets.append(ticket)
            used_tickets.append(ticket)
    return unique_tickets

def create_tickets_by_type(types, tickets):
    tickets_by_type = {}
    used_tickets = []
    for key in types:
        unique_tickets = delite_duplicate(tickets[key], used_tickets)
        tickets_by_type[types[key]] = unique_tickets
    return tickets_by_type

tickets_by_type= create_tickets_by_type(types,tickets)
print(tickets_by_type)