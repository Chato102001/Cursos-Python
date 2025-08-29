def full_name(first_name, last_name, prefix):
    full_name = f'{prefix} {first_name} {last_name}'
    return full_name

print(full_name('Williams', 'Lugo', 'Mr.'))

print(full_name(
    first_name = 'Williams',
    last_name = 'Lugo',
    prefix = 'Mr.'
))

# Combinación mixta.

print(full_name(
    'Williams',
    last_name = 'Lugo',
    prefix = 'Mr.'
))

# NO HACER ESTO
print(full_name(
    'Mr.',
    'Williams',
    'Lugo'
))
# NO HACER ESTO. JAMÁS