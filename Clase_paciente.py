class Paciente:
    def __init__(self,nombre,apellido,edad,genero,correo):
        self._nombre = nombre
        self._apellido = apellido
        self._edad = edad
        self._genero = genero
        self._correo = correo

    # Nombre
    @property
    def nombre(self):
        return self._nombre

    @nombre.setter
    def nombre(self, n_nombre):
        # Mantenemos tu validación de vacío
        if not n_nombre or n_nombre.strip() == '':
            raise ValueError('El nombre no puede estar vacío.')

        # Mantenemos tu validación de texto
        elif not n_nombre.replace(' ', '').isalpha():
            raise ValueError('El nombre debe ser solo texto, por favor.')

        else:
            self._nombre = n_nombre



    # Apellido
    @property
    def apellido(self):
        return self._apellido

    @nombre.setter
    def apellido(self, n_apellido):
        # Mantenemos tu validación de vacío
        if not n_apellido or n_apellido.strip() == '':
            raise ValueError('El nombre no puede estar vacío.')

        # Mantenemos tu validación de texto
        elif not n_apellido.replace(' ', '').isalpha():
            raise ValueError('El nombre debe ser solo texto, por favor.')

        else:
            self._apellido = n_apellido



    # Edad
    @property
    def edad(self):
        return self._edad


    @edad.setter
    def edad(self, n_edad):
        str_edad = str(n_edad)

        if str_edad.isdigit():
            n_edad = int(str_edad)

            if 0 <= n_edad <= 123:
                self._edad = n_edad
            else:
                # Usamos raise con tu mensaje exacto
                raise ValueError('La edad no está dentro del rango permitido.')
        else:
            # Usamos raise con tu mensaje exacto
            raise ValueError('Solo se permiten números enteros y positivos.')



    #Genero
    @property
    def genero(self):
        return self._genero

    @genero.setter
    def genero(self, n_genero):
        n_genero = str(n_genero).lower().strip()
        if n_genero not in ('m', 'f'):
            # Tu mensaje exacto
            raise ValueError('No está dentro de los valores permitidos (m,f)')
        self._genero = n_genero


    @property
    def correo(self):
        return self._correo

    @correo.setter
    def correo(self, n_correo):
        n_correo = str(n_correo).strip()

        if not n_correo or ' ' in n_correo:
            raise ValueError('El correo no puede estar vacío ni contener espacios.')

        dividido = n_correo.split('@')

        if len(dividido) != 2 or '.' not in dividido[1] or not dividido[0] or not dividido[1]:
            raise ValueError('Formato de correo inválido.')

        self._correo = n_correo