## Classical RL

This repository implements classic reinforcement learning (RL) algorithms for finite Markov Decision Processes (MDPs). 


## Project layout
```
.
|-- README.md
|-- mdps/
|   |-- __init__.py
|   |-- mdp.py
|   |-- gridworld.py
|-- algorithms/
|   |-- __init__.py
|   |-- algorithm.py
|   |-- q_learning.py
|-- runners/
|   |-- run_episodic.py
|-- tests/
    |-- __init__.py
    |-- test_q_learning.py
```


## Getting started

- Requires Python 3.10+ and pip

### Windows 
```
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python setup.py
```
If activate fails, try `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process` and rerun. 


## Run an example
```
python examples/run_example.py
```
