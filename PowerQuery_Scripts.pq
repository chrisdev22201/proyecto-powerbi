// ===================================================
// CONSULTAS POWER QUERY - RG TOLEDANO KPIs
// Copia este código en Power Query Editor (Vista Avanzada)
// ===================================================

// --------------------------------------------------
// TABLA: Puntualidad
// --------------------------------------------------
let
    Source = Excel.Workbook(File.Contents("C:\Users\Chris\Documents\PROYECTO POWERBI\Matriz_KPIs_Toledano_PTL-DRIVE.xlsb"), null, true),
    Puntualidad_Sheet = Source{[Item="Puntualidad-Tripulación",Kind="Sheet"]}[Data],
    PromoteHeaders = Table.PromoteHeaders(Puntualidad_Sheet, [PromoteAllScalars=true]),
    
    // Convertir fecha de número serial Excel a fecha
    ConvertirFecha = Table.TransformColumns(PromoteHeaders, {{"Fecha", each 
        if _ is number then Date.From(DateTime.From(#datetime(1899,12,30,0,0,0) + #duration(Number.RoundDown(_), 0, 0, 0)))
        else _
    }}),
    
    // Convertir hora de fracción decimal a Time
    ConvertirHoraLlegada = Table.TransformColumns(ConvertirFecha, {{"Hora Llegada Real", each 
        if _ is number then Time.From(#duration(0, Number.RoundDown(_ * 24), Number.RoundDown(Number.Mod(_ * 24 * 60, 60)), 0))
        else _
    }}),
    
    ConvertirHoraSalida = Table.TransformColumns(ConvertirHoraLlegada, {{"Hora Salida Real", each 
        if _ is number then Time.From(#duration(0, Number.RoundDown(_ * 24), Number.RoundDown(Number.Mod(_ * 24 * 60, 60)), 0))
        else _
    }}),
    
    // Limpiar tipos de datos
    TiposCorrectos = Table.TransformColumnTypes(ConvertirHoraSalida, {
        {"Año", Int64.Type},
        {"Mes", type text},
        {"Semana", Int64.Type},
        {"Quincena", type text},
        {"Coordinador", type text},
        {"Turno", Int64.Type},
        {"Ruta", type text},
        {"Chofer", type text},
        {"Ayudante", type text},
        {"Min Retraso Llegada", type number},
        {"Clasificación Puntualidad", type number},
        {"Cumple Puntualidad", type text},
        {"Min Retraso Salida", type number},
        {"Causa Retraso Salida", type text},
        {"Observaciones", type text}
    }),
    
    // Filtrar filas vacías
    FiltrarVacios = Table.SelectRows(TiposCorrectos, each [Fecha] <> null and [Fecha] <> "Fecha")
in
    FiltrarVacios


// --------------------------------------------------
// TABLA: Operativa_Ruta
// --------------------------------------------------
let
    Source = Excel.Workbook(File.Contents("C:\Users\Chris\Documents\PROYECTO POWERBI\Matriz_KPIs_Toledano_PTL-DRIVE.xlsb"), null, true),
    Operativa_Sheet = Source{[Item="Operativa-Ruta",Kind="Sheet"]}[Data],
    PromoteHeaders = Table.PromoteHeaders(Operativa_Sheet, [PromoteAllScalars=true]),
    
    ConvertirFecha = Table.TransformColumns(PromoteHeaders, {{"Fecha", each 
        if _ is number then Date.From(DateTime.From(#datetime(1899,12,30,0,0,0) + #duration(Number.RoundDown(_), 0, 0, 0)))
        else _
    }}),
    
    TiposCorrectos = Table.TransformColumnTypes(ConvertirFecha, {
        {"Año", Int64.Type},
        {"Mes", type text},
        {"Semana", Int64.Type},
        {"Quincena", type text},
        {"Coordinador", type text},
        {"Turno", Int64.Type},
        {"Ruta", type text},
        {"Chofer", type text},
        {"Ayudante", type text},
        {"Entregas Programadas", type number},
        {"Entregas Completadas", type number},
        {"Fallas Totales", type number},
        {"Fallas PTL", type number},
        {"Fallas Comerciales", type number},
        {"% Efectividad Global", type number},
        {"% Efectividad Operativa PTL", type number},
        {"% Efectividad Comercial", type number},
        {"Incidencias", type text}
    }),
    
    FiltrarVacios = Table.SelectRows(TiposCorrectos, each [Fecha] <> null and [Fecha] <> "Fecha")
in
    FiltrarVacios


// --------------------------------------------------
// TABLA: Merma
// --------------------------------------------------
let
    Source = Excel.Workbook(File.Contents("C:\Users\Chris\Documents\PROYECTO POWERBI\Matriz_KPIs_Toledano_PTL-DRIVE.xlsb"), null, true),
    Merma_Sheet = Source{[Item="Merma",Kind="Sheet"]}[Data],
    PromoteHeaders = Table.PromoteHeaders(Merma_Sheet, [PromoteAllScalars=true]),
    
    ConvertirFecha = Table.TransformColumns(PromoteHeaders, {{"Fecha", each 
        if _ is number then Date.From(DateTime.From(#datetime(1899,12,30,0,0,0) + #duration(Number.RoundDown(_), 0, 0, 0)))
        else _
    }}),
    
    TiposCorrectos = Table.TransformColumnTypes(ConvertirFecha, {
        {"Año", Int64.Type},
        {"Mes", type text},
        {"Semana", Int64.Type},
        {"Quincena", type text},
        {"Coordinador", type text},
        {"Turno", Int64.Type},
        {"Ruta", type text},
        {"Chofer", type text},
        {"Ayudante", type text},
        {"Kg Cargados", type number},
        {"Kg Devueltos", type number},
        {"% Merma", type number},
        {"Observación Merma", type text},
        {"Incidencias", type text}
    }),
    
    FiltrarVacios = Table.SelectRows(TiposCorrectos, each [Fecha] <> null and [Fecha] <> "Fecha")
in
    FiltrarVacios


// --------------------------------------------------
// TABLA: Canastas
// --------------------------------------------------
let
    Source = Excel.Workbook(File.Contents("C:\Users\Chris\Documents\PROYECTO POWERBI\Matriz_KPIs_Toledano_PTL-DRIVE.xlsb"), null, true),
    Canastas_Sheet = Source{[Item="Canastas",Kind="Sheet"]}[Data],
    PromoteHeaders = Table.PromoteHeaders(Canastas_Sheet, [PromoteAllScalars=true]),
    
    ConvertirFecha = Table.TransformColumns(PromoteHeaders, {{"Fecha", each 
        if _ is number then Date.From(DateTime.From(#datetime(1899,12,30,0,0,0) + #duration(Number.RoundDown(_), 0, 0, 0)))
        else _
    }}),
    
    TiposCorrectos = Table.TransformColumnTypes(ConvertirFecha, {
        {"Año", Int64.Type},
        {"Mes", type text},
        {"Semana", Int64.Type},
        {"Quincena", type text},
        {"Coordinador", type text},
        {"Turno", Int64.Type},
        {"Ruta", type text},
        {"Chofer", type text},
        {"Ayudante", type text},
        {"Cajas Agrícolas Entregadas", type number},
        {"Cajas Agrícolas Devueltas", type number},
        {"Saldo de Cajas", type number},
        {"Observación CA", type text}
    }),
    
    FiltrarVacios = Table.SelectRows(TiposCorrectos, each [Fecha] <> null and [Fecha] <> "Fecha")
in
    FiltrarVacios


// --------------------------------------------------
// TABLA: Incidencias_Tripulacion
// --------------------------------------------------
let
    Source = Excel.Workbook(File.Contents("C:\Users\Chris\Documents\PROYECTO POWERBI\Matriz_KPIs_Toledano_PTL-DRIVE.xlsb"), null, true),
    Incidencias_Sheet = Source{[Item="Incidencias-Tripulación",Kind="Sheet"]}[Data],
    PromoteHeaders = Table.PromoteHeaders(Incidencias_Sheet, [PromoteAllScalars=true]),
    
    ConvertirFecha = Table.TransformColumns(PromoteHeaders, {{"Fecha", each 
        if _ is number then Date.From(DateTime.From(#datetime(1899,12,30,0,0,0) + #duration(Number.RoundDown(_), 0, 0, 0)))
        else _
    }}),
    
    TiposCorrectos = Table.TransformColumnTypes(ConvertirFecha, {
        {"Año", Int64.Type},
        {"Mes", type text},
        {"Semana", Int64.Type},
        {"Quincena", type text},
        {"Coordinador", type text},
        {"Turno", Int64.Type},
        {"Ruta", type text},
        {"Chofer", type text},
        {"Categoría", type text},
        {"Descripción", type text},
        {"Gravedad", type text},
        {"Evidencia", type text},
        {"Acción Correctiva", type text}
    }),
    
    FiltrarVacios = Table.SelectRows(TiposCorrectos, each [Fecha] <> null and [Fecha] <> "Fecha")
in
    FiltrarVacios


// --------------------------------------------------
// TABLA: Calendario (Crear Nueva)
// --------------------------------------------------
let
    StartDate = #date(2024, 1, 1),
    EndDate = #date(2025, 12, 31),
    NumDays = Duration.Days(EndDate - StartDate) + 1,
    Dates = List.Dates(StartDate, NumDays, #duration(1, 0, 0, 0)),
    TableFromList = Table.FromList(Dates, Splitter.SplitByNothing(), {"Fecha"}),
    
    AddYear = Table.AddColumn(TableFromList, "Año", each Date.Year([Fecha])),
    AddMonth = Table.AddColumn(AddYear, "Mes", each Date.MonthName([Fecha], "es-MX")),
    AddMonthNum = Table.AddColumn(AddMonth, "MesNum", each Date.Month([Fecha])),
    AddWeek = Table.AddColumn(AddMonthNum, "Semana", each Date.WeekOfYear([Fecha])),
    AddQuincena = Table.AddColumn(AddWeek, "Quincena", each if Date.Day([Fecha]) <= 15 then "Q1" else "Q2"),
    AddDayName = Table.AddColumn(AddQuincena, "DiaSemana", each Date.DayOfWeekName([Fecha], "es-MX")),
    
    TiposCorrectos = Table.TransformColumnTypes(AddDayName, {
        {"Fecha", type date},
        {"Año", Int64.Type},
        {"Mes", type text},
        {"MesNum", Int64.Type},
        {"Semana", Int64.Type},
        {"Quincena", type text},
        {"DiaSemana", type text}
    })
in
    TiposCorrectos
