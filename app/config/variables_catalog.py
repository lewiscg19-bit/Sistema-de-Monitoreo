VARIABLES_CATALOG = {
    "X1": {
        "name": "Antigüedad",
        "type": "int",
        "group": "No financieras"
    },
    "X2": {
        "name": "Número de empleados",
        "type": "int",
        "group": "No financieras"
    },
    "X3": {
        "name": "Sector de actividad",
        "type": "enum",
        "allowed_values": {
            0: "Agricultura",
            1: "Industria",
            2: "Servicios",
            3: "Construcción"
        },
        "group": "No financieras"
    },
    "X4": {
        "name": "Forma jurídica",
        "type": "enum",
        "allowed_values": {
            0: "Cooperativa",
            1: "Sociedad Limitada",
            2: "Sociedad Anónima",
            3: "Otra"
        },
        "group": "No financieras"
    },
    "X5": {
        "name": "Comercio exterior",
        "type": "bool",
        "group": "No financieras"
    },
    "X6": {
        "name": "Número de incidencias judiciales",
        "type": "int",
        "group": "No financieras"
    },
    "X7": {
        "name": "Número de accionistas",
        "type": "int",
        "group": "No financieras"
    },
    "X8": {
        "name": "Tamaño de la empresa",
        "type": "enum",
        "allowed_values": {
            0: "Microempresa",
            1: "Pequeña empresa",
            2: "Mediana empresa"
        },
        "group": "No financieras"
    },
    "X9": {
        "name": "Empresa auditada",
        "type": "bool",
        "group": "No financieras"
    },
    "X10": {
        "name": "Opinión de auditoría",
        "type": "enum",
        "allowed_values": {
            0: "No existe / No auditada",
            1: "Favorable",
            2: "Con salvedades",
            3: "Desfavorable",
            4: "Denegada"
        },
        "group": "No financieras"
    },
    "X11": {
        "name": "Sexo del CEO",
        "type": "enum",
        "allowed_values": {
            0: "Hombre",
            1: "Mujer"
        },
        "group": "No financieras"
    },
    "X12": {
        "name": "Número de órganos sociales activos",
        "type": "int",
        "group": "No financieras"
    },
    "X13": {
        "name": "Porcentaje de participación femenina",
        "type": "float",
        "group": "No financieras"
    },
    "X14": {
        "name": "Días de retraso en presentación de cuentas",
        "type": "int",
        "group": "No financieras"
    },
    "X15": {
        "name": "Empresa familiar",
        "type": "bool",
        "group": "No financieras"
    },

    # A partir de aquí: FINANCIERAS (todas float)

    "X16": {"name": "Rotación de inventario", "type": "float", "group": "Rotaciones"},
    "X17": {"name": "Rotación de tesorería", "type": "float", "group": "Rotaciones"},
    "X18": {"name": "Rotación del activo", "type": "float", "group": "Rotaciones"},
    "X19": {"name": "Rotación del activo no corriente", "type": "float", "group": "Rotaciones"},

    "X20": {"name": "Rentabilidad económica", "type": "float", "group": "Rentabilidad"},
    "X21": {"name": "Rentabilidad de explotación", "type": "float", "group": "Rentabilidad"},
    "X22": {"name": "Rentabilidad financiera", "type": "float", "group": "Rentabilidad"},
    "X23": {"name": "EBITDA / Ingresos por ventas", "type": "float", "group": "Rentabilidad"},
    "X24": {"name": "Ingresos por ventas / Patrimonio neto", "type": "float", "group": "Rentabilidad"},

    "X25": {"name": "EBIT / Gastos financieros", "type": "float", "group": "Deuda"},
    "X26": {"name": "EBITDA / Deuda comercial", "type": "float", "group": "Deuda"},
    "X27": {"name": "Peso específico de la carga financiera", "type": "float", "group": "Deuda"},
    "X28": {"name": "Gastos financieros / Activo total", "type": "float", "group": "Deuda"},
    "X29": {"name": "Gastos financieros / Ingresos por ventas", "type": "float", "group": "Deuda"},
    "X30": {"name": "Gastos financieros / Resultado del ejercicio", "type": "float", "group": "Deuda"},

    "X31": {"name": "Nivel de endeudamiento", "type": "float", "group": "Estructura"},
    "X32": {"name": "Estructura de la deuda por origen", "type": "float", "group": "Estructura"},
    "X33": {"name": "Estructura de la deuda por vencimiento", "type": "float", "group": "Estructura"},
    "X34": {"name": "Activo corriente / Activo total", "type": "float", "group": "Estructura"},

    "X35": {"name": "Activo corriente / Pasivo corriente", "type": "float", "group": "Solvencia"},
    "X36": {"name": "Disponible / Pasivo corriente", "type": "float", "group": "Solvencia"},
    "X37": {"name": "Disponible / Pasivo total", "type": "float", "group": "Solvencia"},
    "X38": {"name": "Disponible + Realizable / Pasivo corriente", "type": "float", "group": "Solvencia"},
    "X39": {"name": "Reservas / Activo total", "type": "float", "group": "Solvencia"},
    "X40": {"name": "Activo corriente - Pasivo corriente / Pasivo total", "type": "float", "group": "Solvencia"},

    "X41": {"name": "Cash-flow de gestión / Ingresos por ventas", "type": "float", "group": "Generación de recursos"},
    "X42": {"name": "Amortización técnica / EBIT", "type": "float", "group": "Generación de recursos"},
    "X43": {"name": "Amortización técnica / Ingresos por ventas", "type": "float", "group": "Generación de recursos"},
}
