# PathFollower acceleration fix — review status

## Change
The Acceleration branch in `Assets/Scripts/RedRunner/Utilities/PathFollower.cs` now scales acceleration and displacement by `Time.deltaTime`. The speed cap remains `maxSpeed`. Negative acceleration is clamped to zero in this branch.

## Assumptions requiring maintainer confirmation
The change interprets `acceleration` as world units/second² and `maxSpeed` as world units/second. Existing serialized values may have been tuned around the previous frame-dependent behavior. The intended units and gameplay feel must be confirmed.

## Test status
- Independent Python mathematical regression check: PASS.
- Unity compilation: NOT RUN.
- Unity play-mode / scene regression: NOT RUN.
- Authored content usage of `PathPoint.MoveType.Acceleration`: NOT CONFIRMED.

Run the model-level check:
```sh
python3 Tests/PathFollowerAccelerationModelTest.py
```

This test models the two formulas; it is not a test of the compiled Unity implementation.

## Scope
Only the user's fork and this feature branch are modified. The upstream BayatGames repository is untouched. No pull request has been opened.
