# Tutorial for basic functionalities of SEMPY core module


## 1. Computing and visualizing Halo Orbits (basic)
This first tutorial will teach you how to compute and visualize Halo Orbits using SEMPY's core modules.
### 1.1 Importing classes and modules
Before running a script it is necessary to import all modules and classes required for the task at hand.
For this tutorial, import the following modules and classes:

```
>>> from src.init.primary import Primary
>>> from src.init.cr3bp import Cr3bp
>>> from src.init.orbit import Halo

>>> import numpy as np
>>> import matplotlib.pyplot as plt
>>> from src.plotting.plotting_module import PlottingOptions, MasterPlotter
```

The Class `Primary` contains all necessary information about Celestial bodies used as primaries of the Circular Restricted Three-Body Problem (CR3BP). The class `Cr3bp` will allow us to build a CR3BP environment and to compute its main characteristics. The class `Halo` contains all bnecessary methods to construct and analyze Halo orbits. The rest of the modules are related to visualization functionalities.

### 1.2 Initializing the CR3BP environment and the Halo orbit
To setup the CR3BP environmentm the user must create a dedicated instance of the `Cr3bp` class. As arguments, the user needs to pass the primaries to the Cr3bp class constructor, `m1` and `m2`, just by using two instances of the `Primary` class. For instance: `Primary.EARTH` and `Primary.MOON`. The primaries that are available in the package can be found in the Primary module. To initialize an Earth-Moon CR3BP system, use the following command:

```
>>> cr3bp = Cr3bp(Primary.EARTH, Primary.MOON)
```

The user must now intialize the orbit they wish to construct. In order to intialize an instance of the `Halo` class, four arguments must be passed to the class constructor. The first one is the cr3bp object 
create before; the second one is the libration point around which we want our spacecraft to orbit; the third one is 
the orbit's family; and the last one is either the nominal Extension parameter or the nominal Jacobi constant, 
that the desired orbit has. The orbit will then be initialized (and later on constructed) according to the database for Libration Point Orbits included in SEMPY.

For this tutorial we wish to initialize a Halo Orbit about the second Earth-Moon Lagrangian point, characterized by a vertical extension parameter in the synodic frame Az = 12000 km. To do so enter the following command:

```
>>> orbit = Halo(cr3bp, cr3bp.l2, Halo.Family.northern, Azdim=12000)
```
### 1.3 Constructing a Halo Orbit from the SEMPY database and accessing its properties

In this step we will construct the Halo orbit initialized in step 1.2. By initializing the orbit like we did, the `orbit.computation()` method will use an initial state vector found in the SEMPY's orbit databse to construct the orbit. Id there is no entry in the database corresponding to the desired orbit or if the user wishes to specify the initial state from which to compute the orbit, please refer to Section 3 of this guide.


In the previous step an instance (orbit) of the class Halo was  created: it contains the required information to perform the orbit computation by just using the `computation()` method. 
To perform this task, use the following line of code:

```
>>> orbit.computation() 
```

The orbit has now been built and all attributes of `orbit` have been defined accordingly and can now be accessed. This includes the period of the Orbit, its propagated states, Jacobi constant, amplitudes ... For more information please read the documentation of the `Orbit` module.

If you want a quick look into all the attributes of the orbit object, just type the following line in the python console:

```
>>> orbit.__dict__
```

To have access to a specific property of the orbit implemented as attribute of the class, e.g. the initial state from which the orbit is propagated, use the following syntax:

```
>>> orbit.state0
```

### 1.4 Visualizing the Orbit

Finally, the CRTBP system and the orbit can be visualized by entering the following lines of code: 


```
>>> plt.ioff()
>>> plot_options = PlottingOptions(names=[True, 'normal'], scale_factor=[True, 3], sci=True, l3=True, l4=False, l5=False)
>>> plot1 = MasterPlotter(plot_options, orbit)
>>> plot1.scene_TD()
>>> plot1.scene_twoD()
```
Note: It is possible to restore the proper scaling for the size of the primaries by entering the plotting option` scale_factor=[True, 1]` (by default set to `scale_factor=[True, 3]` which corresponds to primaries being represented at 1/3rd of their normal size).

For more details on the visualization options, please refer to the plotting module documentation.

## 5. A few words on other features for orbit construction

The `computation()` method has as an argument named `select_fixed_dim`
When nothing is passed to the method, a differential correction procedure 
suitable to large vertical amplitude orbits (Az_estimate > 20 000 km)  is used to construct the orbit.

If `select_fixed_dim` is set to `Halo.DiffCorrFixDim.z0`, the z0 dimension in the synodic frame is fixed for the differential correction procedure. This is recommended for orbits with lower `Az` amplitudes.

```
>>> orbit.computation(Halo.DiffCorrFixDim.z0)
```

If `select_fixed_dim` is equal to `Halo.DiffCorrFixDim.x0`, the x0 dimension in the synodic frame is fixed for the differential correction procedure. This is recommended for orbits with hig `Az` amplitudes.

```
>>> orbit.computation(Halo.DiffCorrFixDim.x0)
```

For more details on the differential correction procedure, please refer to the documentation of the `Halo` and `DiffCorr3D` classes.

## 2. Computing Halo orbits from an interpolation of SEMPY's database

Let's suppose you wish to fully use SEMPy's orbit database to construct a specific Halo orbit from an interpolation of the initial states present in the database. The initial states are interpolated from solutions found in the abacus of the library.

After following step 1.1 and intializing the CR3BP system and Halo orbit as in 1.2, construct the orbit by using the `interpolation` method

And then construct the orbit:

```
>>> orbit.interpolation()
```

## 3. Constructing a Halo Orbit from a provided initial state

Let's suppose you have a precomputed initial state `state0_halo` that you wish to use to initialize your Halo orbit constrcution, without using the database provided by SEMPY. This is especially useful when the database entry corresponding to that specific orbit is still empty.

After following step 1.1 and intializing the CR3BP system as in 1.2, initialize the Halo orbit in almost the same way as before but adding the argument `state0` to the intialization method.

```
>>> orbit = Halo(cr3bp, cr3bp.l2, Halo.Family.southern, state0=state0_halo, Azdim=12000)
```

And then construct the orbit:

```
>>> orbit.computation()
```

Note: It doesn't matter which amplitude parameter `Azdim` is passed in the constructor as long as you specify an initial state from which to construct the orbit. The orbit amplitude attributes will be filled accordingly after the orbit is computed.

## 4. Using `numpy`'s numerical integrators to propagate orbital states with SEMPY

This tuorial is dedicated to users who wish to use `numpy`'s numerical integrators to propagate an initial state `state0` and store the different parameters of the integration within SEMPY's dedicated structure. In this tutorial the user wants to propagte an adimensional state in teh Earth-Moon synodic frame using the CR3BP dynamical equations for a given time. 

 ### 4.1 Importing classes and modules

```
>>> import numpy as np
>>> from src.init.primary import Primary
>>> from src.init.cr3bp import Cr3bp

>>> from src.dynamics.cr3bp_dynamics import Cr3bpDynamics
>>> from src.propagation.propagator import Propagate

>>> from mpl_toolkits.mplot3d import Axes3D
>>> import matplotlib.pyplot as plt
```
### 4.2 Initialization

Initialize the dynamical framework in which you wish to work. For instance, if you wish toi propagate dynamics in the CR3BP:

```
>>> cr3bp = Cr3bp(Primary.EARTH, Primary.MOON)
```

If it hasn't been done yet, set the initial state to be propagated. For instance:

```
>>> state0 = np.array([1.116756261235440, 0, 0.0222299747777274, 0, 0.186527612353890, 0])
```

Select the dynamics used for the propagation and instance them. In our case, the CR3BP adimensional equations in the synodic frame related to the `cr3bp` structure created beforehand:

```
>>> cr3bp_dyna = Cr3bpDynamics(cr3bp, Cr3bpDynamics.Eqm.dimensions6)
```

Set the duration of the propagation. For instance:

```
>>> T = 3.407534811635316
>>> t_span = [0, T]
```

Reminder: in this example the user wishes to propagate an initial adimensional state using the adimensional CR3BP equastions written in standard form the the EARTH-Moon synodic frame. The time will therefore also be adimensional.

### 4.3 Numerical integration
Propagate the state by instancing the `Propagate` class with the propagation parameters of your choice and the dynamics. Parameters which are not specified will be set to their default values. For more information on numerical propagation with SEMPY please refer to the `Propagate` class documentation.

```
propagation = Propagate(cr3bp_dyna, t_span, state0)
```

### 4.4 Plotting the result of the propagation

The user can access the propagated state via the `propagation.stateV` attribute. For more information on otehr properties of the propagated state please refer to the `Propagate` class documentation.

```
>>> plt.rcParams['legend.fontsize'] = 10
>>> fig = plt.figure()
>>> ax = fig.add_subplot(111, projection='3d')
>>> ax.plot(propagation.stateV[0], propagation.stateV[1], propagation.stateV[2], 'y', label='Propagation state0')
>>> ax.legend()
>>> plt.show()
```

## 5. Computing and visualizing several CR3BP orbits and systems simultaneously

If needed, orbits in several different CRTBP systems can be built an and analyzed in the same script.


### 5.1 Imports
```
>>> from src.init.primary import Primary
>>> from src.init.cr3bp import Cr3bp
>>> from src.init.orbit import Halo
>>> import matplotlib.pyplot as plt
>>> from src.plotting.plotting_module import PlottingOptions, MasterPlotter
```
### 5.2 Initialization and Computation

Let's suppose the first CR3BP system of interest is the Earth-Moon one. We start by computing four different orbits within this system about different Lagrangian points.

```
>>> cr3bp = Cr3bp(Primary.EARTH, Primary.MOON)
    
>>> orbit_EM_1 = Halo(cr3bp, cr3bp.l2, Halo.Family.northern, Azdim=12000)
>>> orbit_EM_1.computation()

>>> orbit_EM_2 = Halo(cr3bp, cr3bp.l1, Halo.Family.northern, Azdim=12000)
>>> orbit_EM_2.computation()

>>> orbit_EM_3 = Halo(cr3bp, cr3bp.l3, Halo.Family.northern, Azdim=12000)
>>> orbit_EM_3.computation()

>>> orbit_EM_4 = Halo(cr3bp, cr3bp.l2, Halo.Family.southern, Azdim=12000)
>>> orbit_EM_4.computation()

```

Let's suppose the second CR3BP system of interest is the Sun-Earth one. Here only one orbit is built:

```
>>> cr3bp_SE = Cr3bp(Primary.SUN, Primary.EARTH)
>>> orbit_SE = Halo(cr3bp_SE, cr3bp_SE.l2, Halo.Family.northern, Azdim=125000)
>>> orbit_SE.computation()
```

Finally, the third CRTBP system is the Sun-Jupiter one, with a Halo orbit about L2:

```
>>> cr3bp_SJ = Cr3bp(Primary.SUN, Primary.JUPITER)
>>> orbit_SJ = Halo(cr3bp_SJ, cr3bp_SJ.l2, Halo.Family.northern, Azdim=15000000)
>>> orbit_SJ.computation()

```

### 5.3 Visualization

Let's start by resetting the plotting windows:
```
>>> plt.ioff()
>>> plt.close('all')
 ```

And finally let's instance a different plot for each system.

Earth-Moon system:

```
>>> plot_options = PlottingOptions(names=[True, 'normal'], sci=True, l3=True, l4=False, l5=False)
>>> plot_EM = MasterPlotter(plot_options, orbit_EM_1, orbit_EM_2, orbit_EM_3, orbit_EM_4)  # scale_factor=[True, 3]
>>> plot_EM.scene_TD()
>>> plot_EM.scene_twoD()
```

Sun-Earth system:

```
>>> plot_options_SE = PlottingOptions(names=[True, 'normal'], scale_factor=[True, 10], sci=True, l3=False, l4=False, l5=False)
>>> plot2 = MasterPlotter(plot_options_SE, orbit_SE)
>>> plot2.scene_twoD()
>>> plot2.scene_TD()

```
Sun-Jupiter system:

```
>>> plot_options_SJ = PlottingOptions(names=[True, 'normal'], scale_factor=[True, 20], sci=True, l3=False, l4=False, l5=False)
>>> plot3 = MasterPlotter(plot_options_SJ, orbit_SJ)
>>> plot3.scene_twoD()
>>> plot3.scene_TD()
```