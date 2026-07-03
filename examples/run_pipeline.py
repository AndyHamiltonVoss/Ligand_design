from ligand_design import LigandLibrary, ProteinTarget, LigandDesignPipeline


def main() -> None:
    smiles = [
        "CCO",
        "CCN",
        "CCC",
        "CCCl",
        "CCBr",
        "CC=O",
        "CC#N",
        "COC",
        "CCS",
        "CCF",
    ]
    ids = [f"lig_{i+1}" for i in range(len(smiles))]

    library = LigandLibrary(smiles=smiles, ids=ids)
    target = ProteinTarget(name="ExampleTarget", sequence="MTEYKLVVVGAGGVGKSALTIQLIQNHFVDEYDPTIEDSYRKQVVIDGETCLLDILDTAG")

    pipeline = LigandDesignPipeline(target=target, ligand_library=library, max_steps=5, batch_size=3)
    result = pipeline.run()
    print(result)


if __name__ == "__main__":
    main()
