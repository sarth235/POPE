# Local workaround for HomotopyContinuation 2.22.4 on 64-bit Windows.
# solve!(BinomialSystemSolver) uses MPZ.set_si! on Int64 HNF entries,
# but GMP signed-long arguments are Clong == Int32 on Windows.
# The copies are redundant: hnf!(H_big,U_big,A) rebuilds BOTH matrices.
# Preserve the existing solver algorithm, omitting only the unsafe copies.
# This changes only the current Julia process, not the installed package.
if Sys.iswindows() && sizeof(Clong) < sizeof(Int) && Base.pkgversion(HC) == v"2.22.4"
    @eval HC begin
        function solve!(BSS::BinomialSystemSolver)
            try
                hnf!(BSS.H, BSS.U, BSS.A)
                solve!(BSS, BSS.H, BSS.U)
                if !validate_result(BSS)
                    hnf!(BSS.H_big, BSS.U_big, BSS.A)
                    solve!(BSS, BSS.H_big, BSS.U_big)
                end
            catch e
                isa(e, OverflowError) || rethrow(e)
                hnf!(BSS.H_big, BSS.U_big, BSS.A)
                solve!(BSS, BSS.H_big, BSS.U_big)
            end
            BSS.X
        end
    end
    println("Applied local HomotopyContinuation 2.22.4 Windows GMP conversion workaround.")
end