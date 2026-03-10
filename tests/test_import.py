try:
    import app.models.pal_destiny
    print('Successfully imported app.models.pal_destiny')
    print(f'PalDestiny model: {app.models.pal_destiny.PalDestiny}')
except Exception as e:
    print(f'Error importing app.models.pal_destiny: {str(e)}')
