# Intent of this repository

This repository makes existing mathematical software usable from one typed mathematical language, without giving any program authority over the mathematics.

## What is intended

- **A leaf is replaceable.** The language and its statements do not depend on which program answers. Two programs that answer the same operation must give the same mathematical value.
- **A leaf contains no mathematical definitions.** Categories, operations, hypotheses and laws are defined and proved in [lean-categories](https://github.com/dzackgarza/lean-categories). A leaf adds no Lean code and no definition of its own. Someone who wants a new kind of object formalizes it there first; the interface for the programs is generated from the formalization by the [contract repository](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts).
- **A leaf is small.** It reuses a tested library and translates arguments and results. If much code is needed to connect a routine, the shared binding is improved.
- **A leaf may be partial.** It states exactly the regions on which it answers. A program for finite sets is useful before a program for infinite sets exists. What nobody provides is computed from the claims and is known before a computation starts.
- **Choices are visible.** Where a category leads to another one by two routes that differ, and the formalization has not fixed which one is meant, the author of the leaf that offers the category says so in the manifest. No program chooses while it runs.
- **An algorithm has one owner.** The enumeration of tuples belongs to a sets program. A module program supplies coordinates and says nothing about enumeration. The language obtains the enumeration of ℤⁿ from the two.
- **A mistake in a leaf stays local.** A wrong program gives wrong answers to its own claims. It cannot change a definition, the type of a result, or the behaviour of another program. Its mistakes are found by mathematical statements that were fixed independently of every program.
- **Growth does not reopen earlier work.** A new category or a wider region adds claims and programs. Existing claims keep their meaning.

## What is not intended

- A leaf does not prove that its answers are correct, and it does not report how sure it is.
- A leaf is not complete or incomplete as a whole. Neither one program nor this repository has to cover all operations of a category at once.
- Nobody reviews the code of a leaf in order to trust it, and no leaf is written after reading the code or the tests that will use it.
- The interface is not changed to fit the conventions of an engine. The adapter converts them.

## Order of work

Version 1 shows the whole path from a formal definition to a tested answer on a few operations: the cardinality of sets, maps of finite sets, pointed sets, enumerated sets and their products, coordinates of modules, and sets with injective maps. The ordinary categories follow in version 2, algebras and geometry in version 3, forms and lattices in version 4, and the remaining families in version 5. The [version plan](README.md#version-plan) names the features.

## Source

The design discussion from which these statements were taken is preserved in the [file of this name at revision 0e73ad6](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/0e73ad6a114a810b2726ed3bcbe2eef760985f66/INTENT.md). It describes earlier stages of the system. Where it differs from this document or from the published contract, this document and the contract apply.
