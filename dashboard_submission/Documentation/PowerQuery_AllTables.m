// Create a staging query named AllTables; update FolderPath first.
let
    FolderPath = "C:\\Users\\YOUR_NAME\\Downloads\\Afsha_Bluestock_Dashboard_Submission\\Datasets",
    Files = Folder.Files(FolderPath),
    CsvFiles = Table.SelectRows(Files, each Text.Lower([Extension]) = ".csv"),
    ReadCsv = (fileName as text) as table =>
        let
            Match = Table.SelectRows(CsvFiles, each [Name] = fileName),
            Binary = if Table.RowCount(Match) = 1 then Match{0}[Content] else error "CSV not found: " & fileName,
            Raw = Csv.Document(Binary, [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
            Headers = Table.PromoteHeaders(Raw, [PromoteAllScalars=true])
        in Headers,
    Result = [
        fund_master = ReadCsv("01_fund_master.csv"),
        nav_history = ReadCsv("02_nav_history.csv"),
        aum_by_fund_house = ReadCsv("03_aum_by_fund_house.csv"),
        monthly_sip_inflows = ReadCsv("04_monthly_sip_inflows.csv"),
        category_inflows = ReadCsv("05_category_inflows.csv"),
        industry_folio_count = ReadCsv("06_industry_folio_count.csv"),
        scheme_performance = ReadCsv("07_scheme_performance.csv"),
        investor_transactions = ReadCsv("08_investor_transactions.csv"),
        portfolio_holdings = ReadCsv("09_portfolio_holdings.csv"),
        benchmark_indices = ReadCsv("10_benchmark_indices.csv")
    ]
in Result
