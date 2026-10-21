// ===================================================
// POWER QUERY M - Carga Automática desde Excel
// ===================================================

// Tabla: Puntualidad
let
    Source = Excel.Workbook(File.Contents("C:\\Users\\Chris\\Documents\\PROYECTO POWERBI\\Matriz_KPIs_Toledano_PTL-DRIVE.xlsb"), null, true),
    Puntualidad_Sheet = Source{[Item="Puntualidad-Tripulación",Kind="Sheet"]}[Data],
    PromoteHeaders = Table.PromoteHeaders(Puntualidad_Sheet, [PromoteAllScalars=true]),
    ChangedType = Table.TransformColumnTypes(PromoteHeaders, {
        {"Fecha", type date}
    })
in
    ChangedType

// Tabla: Incidencias
let
    Source = Excel.Workbook(File.Contents("C:\\Users\\Chris\\Documents\\PROYECTO POWERBI\\Matriz_KPIs_Toledano_PTL-DRIVE.xlsb"), null, true),
    Incidencias_Sheet = Source{[Item="Incidencias-Tripulación",Kind="Sheet"]}[Data],
    PromoteHeaders = Table.PromoteHeaders(Incidencias_Sheet, [PromoteAllScalars=true]),
    ChangedType = Table.TransformColumnTypes(PromoteHeaders, {
        {"Fecha", type date}
    })
in
    ChangedType

// Tabla: Operativa_Ruta
let
    Source = Excel.Workbook(File.Contents("C:\\Users\\Chris\\Documents\\PROYECTO POWERBI\\Matriz_KPIs_Toledano_PTL-DRIVE.xlsb"), null, true),
    Operativa_Ruta_Sheet = Source{[Item="Operativa-Ruta",Kind="Sheet"]}[Data],
    PromoteHeaders = Table.PromoteHeaders(Operativa_Ruta_Sheet, [PromoteAllScalars=true]),
    ChangedType = Table.TransformColumnTypes(PromoteHeaders, {
        {"Fecha", type date}
    })
in
    ChangedType

// Tabla: Canastas
let
    Source = Excel.Workbook(File.Contents("C:\\Users\\Chris\\Documents\\PROYECTO POWERBI\\Matriz_KPIs_Toledano_PTL-DRIVE.xlsb"), null, true),
    Canastas_Sheet = Source{[Item="Canastas",Kind="Sheet"]}[Data],
    PromoteHeaders = Table.PromoteHeaders(Canastas_Sheet, [PromoteAllScalars=true]),
    ChangedType = Table.TransformColumnTypes(PromoteHeaders, {
        {"Fecha", type date}
    })
in
    ChangedType

// Tabla: Merma
let
    Source = Excel.Workbook(File.Contents("C:\\Users\\Chris\\Documents\\PROYECTO POWERBI\\Matriz_KPIs_Toledano_PTL-DRIVE.xlsb"), null, true),
    Merma_Sheet = Source{[Item="Merma",Kind="Sheet"]}[Data],
    PromoteHeaders = Table.PromoteHeaders(Merma_Sheet, [PromoteAllScalars=true]),
    ChangedType = Table.TransformColumnTypes(PromoteHeaders, {
        {"Fecha", type date}
    })
in
    ChangedType

// Tabla: Calendario
let
    Source = Excel.Workbook(File.Contents("C:\\Users\\Chris\\Documents\\PROYECTO POWERBI\\Matriz_KPIs_Toledano_PTL-DRIVE.xlsb"), null, true),
    Calendario_Sheet = Source{[Item="None",Kind="Sheet"]}[Data],
    PromoteHeaders = Table.PromoteHeaders(Calendario_Sheet, [PromoteAllScalars=true]),
    ChangedType = Table.TransformColumnTypes(PromoteHeaders, {
        {"Fecha", type date}
    })
in
    ChangedType

