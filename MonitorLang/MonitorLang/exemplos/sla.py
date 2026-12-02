# Codigo gerado pelo MonitorLang

mon_total = 1000
mon_sucesso = 980
mon_sla = float(((mon_sucesso / mon_total) * 100))
print('SLA calculado:')
print(mon_sla)
if (mon_sla >= 99):
    print('SLA atingido')
else:
    print('SLA abaixo da meta')
