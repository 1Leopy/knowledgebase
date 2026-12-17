"""Write the UNILAG CCMAS Systems Engineering course guide: one `kind: guide` page per course
in unilag-ccmas-systems-engineering/<level>l/, plus the subject index, and check that every
link points to a file that exists.

    python3 scripts/ccmas-guide.py    # run from the vault root

Same layout as the old-curriculum guide (scripts/old-unilag-guide.py, whose contents layout
this script imports): under each topic, every part (lesson `##` heading) you read, in order.

COURSES below is the source of truth. The course list comes from
sources/ccmas-systems-engineering-courses.md (the department's 2024–2026 student handbook,
section 5.1); the topics come from the handbook's section 5.2, "Course Contents and Outcomes".
Each topic is ("Topic", ["subject/lesson-path"]) or ("Topic", NW) for "not written yet".
Topic order is learning order, not always the handbook's order. A course whose topics are
not mapped yet has no `topics` key and gets a details-only page; add its topics and rerun.
Then run `python3 scripts/lesson-ids.py --assign` to give new pages ids (existing ids are kept).

The pages are generated: edit this file and rerun, never the pages.
"""
import importlib.util, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
spec = importlib.util.spec_from_file_location("old_guide", HERE / "old-unilag-guide.py")
og = importlib.util.module_from_spec(spec)
spec.loader.exec_module(og)
og.SUBTOPICS = {}          # no past-paper sub-topic data for this curriculum yet
og.MANUAL = set()

ROOT = og.ROOT
SUBJ = "unilag-ccmas-systems-engineering"
NW = None
link, contents, SEM = og.link, og.contents, og.SEM

OPTIONS = {
    1: "Multiphysical Systems",
    2: "Artificial Intelligence and Machine Learning Systems",
    3: "Industrial Systems",
    4: "Electronics and Control Systems",
    5: "Bioinspired and Energy Systems",
}

def C(level, sem, code, title, units, status, **kw):
    return dict(level=level, sem=sem, code=code, title=title, units=units,
                status={"C": "Compulsory", "E": "Elective"}[status], **kw)

COURSES = [
  # ---------------- 100 Level, first semester ----------------
  C(100, 1, "GST 111", "Communication in English", "2", "C", topics=[
    ("Sounds of English: vowels, consonants, phonetics and phonology", NW),
    ("Word classes", ["english-writing/02-parts-of-speech"]),
    ("Word formation", NW),
    ("The sentence and its types", ["english-writing/03-the-sentence"]),
    ("Tense", ["english-writing/06-tenses-1"]),
    ("Concord", ["english-writing/04-concord-1"]),
    ("Modality", NW),
    ("Reading and comprehension skills", ["english-writing/16-reading-for-meaning"]),
    ("Logical and critical thinking: syllogisms, inductive and deductive argument", NW),
    ("Ethics, copyright and infringement", NW),
    ("Pre-writing: brainstorming and outlining", NW),
    ("Paragraphing", ["english-writing/14-paragraphs"]),
    ("Punctuation", ["english-writing/08-full-stops-and-commas"]),
    ("Editing and proofreading", ["english-writing/15-cutting-and-editing"]),
    ("Writing a summary", ["english-writing/17-summaries"]),
    ("Writing letters", ["english-writing/18-emails-and-formal-letters"]),
    ("Writing a curriculum vitae", ["job-search/09-your-cv"]),
    ("Report writing", ["engineering-design-and-prototyping/36-technical-communication"]),
    ("Essays and note-making", NW),
    ("ICT in modern language learning", NW),
    ("The art of public speaking", NW),
  ]),
  C(100, 1, "GET 101", "Engineer in Society", "1", "C", topics=[
    ("History, evolution and philosophy of science, engineering and technology", ["engineers-in-society/01-the-philosophy-of-science"]),
    ("The engineering profession, the engineering family and professional bodies", NW),
    ("Engineers' code of conduct and ethics", ["engineering-design-and-prototyping/35-professional-practice"]),
    ("Sustainable development, innovation, infrastructure and nation building", ["engineers-in-society/02-engineers-in-nation-building"]),
    ("Safety and risk analysis in engineering practice", ["engineering-design-and-prototyping/32-safety-and-risk"]),
    ("Engineering competency skills: technical, soft and digital", NW),
  ]),
  C(100, 1, "CHM 101", "General Chemistry I", "2", "C", topics=[
    ("Atoms, molecules, elements, compounds and chemical reactions", NW),
    ("Modern electronic theory of atoms", NW),
    ("Electronic configuration and the periodic table", NW),
    ("Hybridisation and the shapes of simple molecules", NW),
    ("Chemical bonding, valence forces and intermolecular forces", NW),
    ("The structure of solids", NW),
    ("Chemical equations and stoichiometry", NW),
    ("The kinetic theory of matter and the properties of gases", NW),
    ("Elementary thermochemistry", NW),
    ("Rates of reaction and equilibrium", NW),
    ("Acids, bases and salts", NW),
    ("Redox reactions and electrochemistry", NW),
    ("Radioactivity", NW),
  ]),
  C(100, 1, "CHM 107", "General Practical Chemistry I", "1", "C",
    note="Laboratory experiments on the topics of CHM 101 and CHM 102: acid-base titrations, qualitative analysis, redox reactions, gravimetric analysis, and analysing and presenting the data."),
  C(100, 1, "MTH 101", "Elementary Mathematics I", "2", "C", topics=[
    ("Sets, subsets, union, intersection, complements and Venn diagrams", ["mathematics/01-core/01-numbers/04-sets/01-sets"]),
    ("Real numbers, integers, rational and irrational numbers", ["mathematics/01-core/00-foundations/01-number-systems"]),
    ("Mathematical induction", ["mathematics/02-discrete-math/05-induction-and-recursion"]),
    ("Real sequences", ["mathematics/06-calculus/08-real-analysis/01-sequences-and-convergence"]),
    ("Series", ["mathematics/06-calculus/08-real-analysis/02-series-and-convergence-tests"]),
    ("The theory of quadratic equations", NW),
    ("The binomial theorem", NW),
    ("Complex numbers, their algebra and the Argand diagram", ["mathematics/01-core/01-numbers/06-complex-numbers/01-complex-numbers"]),
    ("De Moivre's theorem and nth roots of unity", ["mathematics/01-core/01-numbers/06-complex-numbers/02-de-moivres-theorem-and-roots-of-unity"]),
    ("Circular measure, the unit circle and trigonometric functions of any angle", ["mathematics/03-geometry-trigonometry/04-trigonometry/02-graphs-and-identities"]),
    ("Trigonometric identities: addition and factor formulae", ["mathematics/03-geometry-trigonometry/04-trigonometry/02-graphs-and-identities"]),
  ]),
  C(100, 1, "PHY 101", "General Physics I", "3", "C", topics=[
    ("Space, time, units and dimensions", NW),
    ("Vectors and scalars", ["mathematics/04-linear-algebra/02-vectors/01-vectors-1"]),
    ("Differentiating vectors: displacement, velocity and acceleration", ["mathematics/06-calculus/07-vector-calculus/01-vector-functions"]),
    ("Kinematics and relative motion", ["rigid-body-dynamics/01-kinematics-of-a-particle"]),
    ("Newton's laws of motion", ["statics/01-forces-and-newtons-laws"]),
    ("Equations of motion and applying Newtonian mechanics", ["rigid-body-dynamics/02-kinetics-of-a-particle"]),
    ("Conservation principles: momentum, work, kinetic and potential energy", ["rigid-body-dynamics/03-energy-and-momentum-methods"]),
    ("Systems of particles and the centre of mass", ["rigid-body-dynamics/11-systems-of-particles-and-rigid-bodies"]),
    ("Rotational motion, torque and angular momentum", ["rigid-body-dynamics/10-angular-velocity-and-angular-momentum"]),
    ("Moments of inertia", ["rigid-body-dynamics/08-moments-and-products-of-inertia"]),
    ("Gyroscopes and precession", ["rigid-body-dynamics/15-spinning-tops-and-gyrostats"]),
    ("Gravitation, Kepler's laws, escape velocity and orbits", ["astronomy/06-gravity-and-relativity"]),
  ]),
  C(100, 1, "PHY 107", "General Physics Practical I", "1", "C", topics=[
    ("The treatment of measurement errors", ["mathematics/05-probability-statistics/04-random-variables-and-distributions/05-the-theory-of-errors"]),
    ("Graphical analysis of results", NW),
    ("Experiments with meters, the oscilloscope, mechanical and resonant systems, light, heat and viscosity", NW),
  ]),
  C(100, 1, "LAG-GET 103", "Engineering Applied Mathematics", "2", "C", prereq="MTH 101", topics=[
    ("Vectors in one to three dimensions and their components", ["mathematics/04-linear-algebra/02-vectors/01-vectors-1"]),
    ("Direction cosines", ["mathematics/04-linear-algebra/02-vectors/05-direction-cosines"]),
    ("Linear independence", ["mathematics/04-linear-algebra/04-vector-spaces/01-vector-spaces"]),
    ("Scalar and vector products", ["mathematics/04-linear-algebra/02-vectors/03-vectors-3"]),
    ("Differentiating and integrating vectors", ["mathematics/06-calculus/07-vector-calculus/01-vector-functions"]),
    ("Straight lines and circles", ["mathematics/03-geometry-trigonometry/03-coordinate-geometry/01-coordinate-geometry"]),
    ("The parabola, ellipse and hyperbola, with tangents and normals", NW),
    ("Kinematics of a particle in a plane", ["rigid-body-dynamics/01-kinematics-of-a-particle"]),
    ("Laws of motion under gravity, projectiles and resisted vertical motion", ["rigid-body-dynamics/02-kinetics-of-a-particle"]),
    ("The elastic string and the simple pendulum", NW),
    ("Impulse and the impact of smooth spheres", ["rigid-body-dynamics/04-impulsive-motion"]),
  ]),
  C(100, 1, "LAG-SSG 152", "Introduction to Systems Engineering", "1", "C", topics=[
    ("Systems engineering overview", ["systems-engineering/01-what-systems-engineering-is"]),
    ("The systems engineering process and the system development life cycle", ["systems-engineering/06-the-lifecycle-and-the-v-model"]),
    ("Problem definition", ["engineering-design-and-prototyping/04-problem-definition"]),
    ("Requirements analysis", ["systems-engineering/05-requirements"]),
    ("Functional analysis, architecting and concept definition", ["systems-engineering/07-architecture-and-interfaces"]),
    ("MBSE", ["systems-engineering/10-mbse-and-modelling"]),
    ("Design decision support", ["systems-engineering/08-trade-studies"]),
    ("Risk management", ["systems-engineering/11-risk-and-failure-analysis"]),
    ("Software systems engineering", NW),
    ("System integration, verification and validation", ["systems-engineering/09-verification-and-validation"]),
    ("Production, deployment, operations and disposal", ["systems-engineering/06-the-lifecycle-and-the-v-model"]),
    ("Specialty engineering", NW),
    ("Systems of systems, enterprise systems and agile systems engineering", NW),
  ]),
  # ---------------- 100 Level, second semester ----------------
  C(100, 2, "GST 112", "Nigerian People and Culture", "2", "C", topics=[
    ("Nigerian history, culture and art up to 1800", NW),
    ("Nigeria under colonial rule", NW),
    ("The evolution of Nigeria as a political unit", NW),
    ("Nigeria and the challenges of nation building", NW),
    ("Trade and the economics of self-reliance", NW),
    ("Social justice and national development", NW),
    ("Individuals, norms and values", NW),
    ("Re-orientation, moral and national values", NW),
    ("Current socio-political and cultural developments in Nigeria", NW),
  ]),
  C(100, 2, "GET 102", "Introduction to Graphics and Solid Modelling I", "2", "C", topics=[
    ("Design thinking", ["engineering-design-and-prototyping/39-design-thinking"]),
    ("Engineering drawings: first and third angle orthographic projection", ["engineering-design-and-prototyping/23-engineering-drawings-and-dfma"]),
    ("Isometric projection, sectioning, conic sections and development", NW),
    ("Freehand and guided sketching", NW),
    ("Solid modelling in design, prototyping and product-making", ["engineering-design-and-prototyping/20-cad-and-simulation"]),
    ("Professional design tools: Fusion 360, SolidWorks, Solid Edge", ["engineering-design-and-prototyping/21-cad-packages"]),
    ("Sheet metal and surface modelling", NW),
    ("Material selection and rendering", ["engineering-materials-and-the-environment/08-materials-selection-1"]),
  ]),
  C(100, 2, "CHM 102", "General Chemistry II", "2", "C", topics=[
    ("Organic chemistry: its history and importance; fullerenes and nanochemistry", NW),
    ("Electronic theory in organic chemistry", NW),
    ("Isolating, purifying and finding the structure of organic compounds", NW),
    ("Nomenclature and functional groups", NW),
    ("Reaction mechanisms and kinetics", NW),
    ("Stereochemistry", NW),
    ("Hydrocarbons, alcohols, ethers, amines, halides, nitriles, aldehydes, ketones and acids", NW),
    ("Selected metals and non-metals; groups IA, IIA and IVA", NW),
    ("Transition metal chemistry", NW),
  ]),
  C(100, 2, "CHM 108", "General Practical Chemistry II", "1", "C",
    note="A continuation of CHM 107, adding functional group analysis and quantitative analysis by volumetric methods."),
  C(100, 2, "MTH 102", "Elementary Mathematics II", "2", "C", topics=[
    ("Functions of a real variable, graphs and limits", ["mathematics/06-calculus/02-calculus-1/02-limit-of-function/01-definition"]),
    ("Continuity", ["mathematics/06-calculus/02-calculus-1/04-continuity/01-definition"]),
    ("The derivative as a rate of change", ["mathematics/06-calculus/02-calculus-1/06-defining-derivative/01-definition"]),
    ("Techniques of differentiation", ["mathematics/06-calculus/02-calculus-1/07-derivative-rules/01-rules"]),
    ("Maxima and minima", ["mathematics/06-calculus/02-calculus-1/08-applications/01-related-rates"]),
    ("Curve sketching", ["mathematics/06-calculus/02-calculus-1/10-curve-sketching/01-curve-sketching"]),
    ("Integration and definite integrals", ["mathematics/06-calculus/03-calculus-2/01-integration-by-parts"]),
    ("Reduction formulae", ["mathematics/06-calculus/03-calculus-2/06-reduction-formulae"]),
    ("Areas and volumes", ["mathematics/06-calculus/03-calculus-2/03-applications"]),
    ("Approximate integration: the trapezium and Simpson's rules", ["mathematics/07-applied-and-computational/01-numerical-methods/10-numerical-integration/02-quadrature-rules"]),
  ]),
  C(100, 2, "PHY 102", "General Physics II", "3", "C", topics=[
    ("Heat, temperature and temperature scales", NW),
    ("The gas laws and the general gas equation", NW),
    ("Thermal conductivity", NW),
    ("The zeroth, first and second laws of thermodynamics; heat engines and entropy", NW),
    ("The kinetic theory of gases", NW),
    ("Elasticity: Hooke's law, Young's, shear and bulk moduli", ["continuum-mechanics/08-linear-elasticity"]),
    ("Hydrostatics: pressure, buoyancy and Archimedes' principle", NW),
    ("Bernoulli's equation and incompressible flow", NW),
    ("Surface tension, adhesion, cohesion and capillarity", NW),
    ("Viscosity", ["continuum-mechanics/11-viscous-fluids-and-navier-stokes"]),
  ]),
  C(100, 2, "PHY 108", "General Physics Practical II", "1", "C",
    note="A continuation of PHY 107: the practical side of the second-semester physics courses, with the same weight on quantitative measurement, treating measurement errors and graphical analysis."),
  C(100, 2, "LAG-PHY 104", "General Physics IV (Vibration, Waves and Optics)", "2", "C", topics=[
    ("Simple harmonic motion and the energy in a vibrating system", NW),
    ("Damped motion, resonance and transients", NW),
    ("Coupled oscillators and normal modes", NW),
    ("Waves: transverse and longitudinal, superposition, interference, diffraction and polarisation", NW),
    ("The wave equation in one, two and three dimensions", NW),
    ("Phase and group velocity, echoes, beats and the Doppler effect", NW),
    ("Sound in gases, liquids and solids", NW),
    ("The nature of light, reflection and refraction", NW),
    ("Thin lenses and optical instruments", NW),
    ("Wave optics: dispersion, Huygens' principle, interference and diffraction", NW),
  ]),
  C(100, 2, "LAG-GET 112", "Probability", "3", "C", topics=[
    ("Permutations and combinations", ["mathematics/02-discrete-math/06-combinatorics-and-counting"]),
    ("Concepts and principles of probability", ["mathematics/05-probability-statistics/03-probability/01-probability"]),
    ("Bayes' theorem", ["machine-learning/04-probability-and-statistics/03-bayes-theorem"]),
    ("Discrete and continuous random variables, expectation and variance", ["mathematics/05-probability-statistics/04-random-variables-and-distributions/01-distributions"]),
    ("The binomial, geometric, Poisson and normal distributions", ["mathematics/05-probability-statistics/04-random-variables-and-distributions/01-distributions"]),
    ("Sampling distributions and the central limit theorem", ["mathematics/05-probability-statistics/05-inference-and-estimation/01-inference"]),
    ("Exploratory data analysis: frequency graphs, histograms, stem-and-leaf plots, bar charts and scatter plots", ["mathematics/05-probability-statistics/01-descriptive-statistics/01-descriptive-statistics"]),
    ("Principal component analysis", ["machine-learning/06-classical-ml/30-dimensionality-reduction-pca"]),
    ("Using Microsoft Excel", NW),
  ]),
  # ---------------- 200 Level, first semester ----------------
  C(200, 1, "ENT 211", "Entrepreneurship and Innovation", "2", "C", topics=[
    ("Entrepreneurship and intrapreneurship: theories, rationale and relevance", NW),
    ("Characteristics of entrepreneurs", NW),
    ("Entrepreneurial thinking: critical, reflective and creative", NW),
    ("Innovation: its dimensions, change and knowledge", NW),
    ("Enterprise formation: business plans, forms of ownership, registration, alliances and joint ventures", NW),
    ("Contemporary issues: knowledge, skills, technology and intellectual property", NW),
    ("Entrepreneurship in Nigeria", NW),
    ("Basic principles of e-commerce", NW),
  ]),
  C(200, 1, "GET 201", "Applied Electricity I", "3", "C", topics=[
    ("Charge, current and electric fields", ["how-computers-work/01-electricity/01-charge-current-and-voltage"]),
    ("Resistance and Ohm's law", ["how-computers-work/01-electricity/02-resistance-and-ohms-law"]),
    ("Magnetic fields and B-H curves", NW),
    ("Kirchhoff's laws", ["how-computers-work/01-electricity/03-circuit-laws"]),
    ("Superposition, Thevenin, Norton and reciprocity theorems", NW),
    ("RL, RC and RLC circuits", NW),
    ("DC and AC bridges; measuring resistance, capacitance and inductance", NW),
    ("Transducers", ["mechatronics/05-sensors-and-transducers"]),
    ("Single-phase AC circuits in j-notation: impedance, admittance and susceptance", NW),
  ]),
  C(200, 1, "GET 205", "Fundamentals of Fluid Mechanics", "3", "C", topics=[
    ("Fluid properties", ["continuum-mechanics/11-viscous-fluids-and-navier-stokes"]),
    ("Hydrostatics", NW),
    ("Mass, momentum and energy conservation for a control volume", ["continuum-mechanics/14-conservation-laws-for-a-control-volume"]),
    ("Flow measurement in pipes", NW),
    ("Dimensional analysis and similitude", NW),
    ("Two-dimensional flows", NW),
    ("Hydropower systems", NW),
  ]),
  C(200, 1, "GET 209", "Engineering Mathematics I", "3", "C", topics=[
    ("Limits and continuity", ["mathematics/06-calculus/02-calculus-1/02-limit-of-function/01-definition"]),
    ("Differentiation", ["mathematics/06-calculus/02-calculus-1/07-derivative-rules/01-rules"]),
    ("Linear first-order differential equations", ["mathematics/06-calculus/05-ode/02-first-order-odes-1"]),
    ("Partial derivatives and composite functions", ["mathematics/06-calculus/04-calculus-3/01-partial-derivatives"]),
    ("Total derivatives", ["mathematics/06-calculus/04-calculus-3/04-total-differentials"]),
    ("Matrices and determinants", ["mathematics/04-linear-algebra/01-matrices-and-determinants/01-matrices-and-determinants"]),
    ("Vector algebra", ["mathematics/04-linear-algebra/02-vectors/01-vectors-1"]),
    ("Vector calculus and directional derivatives", ["mathematics/06-calculus/07-vector-calculus/02-vector-fields-divergence-and-curl"]),
  ]),
  C(200, 1, "GET 211", "Computing and Software Engineering", "3", "C", topics=[
    ("Computers and computing", ["computer-architecture/01-what-architecture-is"]),
    ("Computer organisation: memory, registers and addressing", ["computer-architecture/03-instruction-sets"]),
    ("Boolean algebra", ["how-computers-work/04-logic/02-boolean-algebra"]),
    ("Floating-point arithmetic and representing non-numeric information", ["computer-architecture/02-data-representation"]),
    ("Problem-solving and algorithm development: flowcharts and pseudocode", ["programming-fundamentals/11-planning-before-you-type"]),
    ("Data models and data structures", ["programming-fundamentals/07-collections"]),
    ("Software and operating systems", NW),
    ("Operators and operator precedence", ["programming-fundamentals/04-syntax-and-the-shape-of-a-statement"]),
    ("The components of a program", ["programming-fundamentals/01-what-a-program-actually-is"]),
    ("Object-oriented, structured and visual programming", ["programming-fundamentals/14-programming-paradigms"]),
    ("MATLAB in engineering", ["languages/11-matlab/01-the-matlab-environment"]),
    ("ICT fundamentals and the Internet of Things", ["hardware/08-iot-architecture"]),
    ("Elements of software engineering", ["software-engineering/01-what-software-engineering-is"]),
  ]),
  C(200, 1, "SSG 203", "Solid Modelling and Design", "2", "C", prereq="GET 102", topics=[
    ("Solid, surface and shell modelling; faces, bodies and intersections", ["engineering-design-and-prototyping/20-cad-and-simulation"]),
    ("Component-based design and assemblies with motion constraints", NW),
    ("Constrained motion and animation", NW),
    ("Electronics modelling: component libraries, schematics and board layout", ["hardware/10-kicad-basics"]),
    ("Parametric modelling and adaptive design", ["engineering-design-and-prototyping/21-cad-packages"]),
    ("Simulation for material optimisation", ["engineering-design-and-prototyping/22-multi-objective-design-optimisation"]),
    ("Designing for manufacturing", ["engineering-design-and-prototyping/23-engineering-drawings-and-dfma"]),
    ("Additive and subtractive manufacturing: 3D printing, laser cutting and CNC", ["engineering-design-and-prototyping/28-rapid-prototyping"]),
  ]),
  C(200, 1, "LAG-GET 207", "Applied Mechanics", "3", "C", topics=[
    ("Fundamentals of mechanics", ["statics/01-forces-and-newtons-laws"]),
    ("Forces in a plane and equivalent systems of forces", ["statics/02-equilibrium-of-coplanar-forces"]),
    ("Equilibrium of rigid bodies in two and three dimensions", ["statics/04-equilibrium-of-rigid-bodies"]),
    ("Distributed forces", ["statics/05-distributed-forces"]),
    ("Centroids and centres of mass", ["statics/06-centroids-and-centres-of-gravity"]),
    ("Analysis of simple structures and machine parts", ["statics/08-trusses-and-structures"]),
    ("Friction", ["statics/10-friction"]),
    ("Moments of inertia", ["statics/07-moments-of-inertia"]),
    ("The principle of virtual work", NW),
    ("Kinematics of particles: rectilinear and curvilinear motion", ["rigid-body-dynamics/01-kinematics-of-a-particle"]),
    ("Kinetics of particles: force, mass and acceleration", ["rigid-body-dynamics/02-kinetics-of-a-particle"]),
    ("Kinetics of particles: work, energy, impulse and momentum", ["rigid-body-dynamics/03-energy-and-momentum-methods"]),
    ("Kinematics of rigid bodies", ["rigid-body-dynamics/12-rotation-about-a-fixed-axis-and-plane-motion"]),
    ("Kinetics of rigid bodies: forces, accelerations, work, energy, impulse and momentum", ["rigid-body-dynamics/11-systems-of-particles-and-rigid-bodies"]),
  ]),
  C(200, 1, "LAG-EEG 213", "Signals and Systems Theory", "2", "C", topics=[
    ("System modelling", ["control-theory/03-modelling-1"]),
    ("Analog signals", ["digital-signal-processing/01-signals-and-systems"]),
    ("Convolution and correlation", ["digital-signal-processing/05-convolution-and-lti-systems"]),
    ("The Fourier transform", ["digital-signal-processing/03-the-frequency-domain"]),
    ("The Laplace transform", ["mathematics/06-calculus/10-fourier-and-transforms/04-the-laplace-transform"]),
    ("Random processes", ["mathematics/05-probability-statistics/06-stochastic-processes/02-continuous-time-stochastic-processes"]),
    ("Sampled signals and systems", ["digital-signal-processing/02-sampling-and-aliasing"]),
    ("Discrete transforms and the z-transform", ["control-theory/48-digital-control-1"]),
    ("Analog and digital filters", ["digital-signal-processing/07-digital-filters"]),
    ("Control strategies: open loop, feedforward and feedback", ["control-theory/01-what-control-theory-is-1"]),
    ("Stability analysis", ["control-theory/16-stability-1"]),
    ("Performance analysis", ["control-theory/14-time-response-1"]),
    ("Sensitivity analysis", ["control-theory/20-sensitivity-to-parameter-changes"]),
    ("Frequency-domain design, lag and lead compensation", ["control-theory/26-frequency-response-1"]),
    ("PID controllers", ["control-theory/21-pid-control-1"]),
    ("Elements of non-linear control", ["control-theory/50-nonlinear-systems"]),
  ]),
  # ---------------- 200 Level, second semester ----------------
  C(200, 2, "GST 212", "Philosophy, Logic and Human Existence", "2", "C", topics=[
    ("The scope, branches and problems of philosophy", ["engineers-in-society/01-the-philosophy-of-science"]),
    ("Logic as the tool of philosophy; symbolic logic and rules of inference", ["mathematics/02-discrete-math/02-logic"]),
    ("Syllogisms", NW),
    ("Informal fallacies, laws of thought and the nature of arguments", NW),
    ("Valid and invalid arguments: deduction, induction and inference", ["mathematics/02-discrete-math/03-proof-techniques"]),
    ("Creative and critical thinking", NW),
    ("Philosophy and human existence: politics, conduct, religion, values and character", NW),
  ]),
  C(200, 2, "GET 202", "Engineering Materials", "3", "C", topics=[
    ("Basic materials science: atomic structure, bonding and crystal structures", ["engineering-materials-and-the-environment/01-what-engineering-materials-are"]),
    ("Metals and alloys: classes, extraction, iron, steel and aluminium", ["engineering-materials-and-the-environment/02-metals-and-alloys"]),
    ("Phase diagrams and the iron-carbon diagram", NW),
    ("Selecting and applying metals and alloys", ["engineering-materials-and-the-environment/08-materials-selection-1"]),
    ("Ceramics and glass", ["engineering-materials-and-the-environment/03-ceramics-and-glasses"]),
    ("Polymers: chemistry, crystallisation, degradation, thermoplastics and thermosets", ["engineering-design-and-prototyping/24-materials-polymers-and-frames"]),
    ("Composites", ["engineering-materials-and-the-environment/04-composites"]),
    ("Nanomaterials and how they are processed", ["engineering-materials-and-the-environment/16-new-and-developing-materials"]),
    ("Integrity assessment: how design, processing and assembly affect service life", NW),
    ("Metallography and fractography", NW),
    ("Mechanical testing: tensile, compressive, hardness, impact and fatigue", ["engineering-materials-and-the-environment/05-mechanical-properties"]),
    ("Non-destructive testing: dye penetrant, X-ray and eddy current", NW),
  ]),
  C(200, 2, "GET 206", "Fundamentals of Engineering Thermodynamics", "3", "C", topics=[
    ("Basic concepts and the zeroth, first, second and third laws", NW),
    ("Properties of pure substances: P-v-T behaviour and state diagrams", NW),
    ("Corresponding states, compressibility and reduced properties", NW),
    ("The ideal gas, specific heats and polytropic processes", NW),
    ("The first law for closed and open systems: heat and work", NW),
    ("The steady flow energy equation", ["continuum-mechanics/14-conservation-laws-for-a-control-volume"]),
    ("The second law, heat cycles and efficiencies", NW),
    ("Ideal gas cycles: Carnot, steam and gas turbines, refrigeration", NW),
  ]),
  C(200, 2, "GET 208", "Strength of Materials", "3", "C", topics=[
    ("Equilibrium of structural systems", ["statics/04-equilibrium-of-rigid-bodies"]),
    ("Stress-strain relations and the generalised Hooke's law", ["continuum-mechanics/08-linear-elasticity"]),
    ("Composite members and stresses from loading and temperature changes", NW),
    ("Shear force and bending moment in beams", ["statics/09-beams-and-cables"]),
    ("Bending stresses: beam theory", ["continuum-mechanics/09-beams-and-structures"]),
    ("Torsion of circular members", ["continuum-mechanics/09-beams-and-structures"]),
    ("Stress and strain transformation and Mohr's circle", ["continuum-mechanics/05-stress"]),
    ("Elastic buckling of columns", ["continuum-mechanics/09-beams-and-structures"]),
  ]),
  C(200, 2, "GET 210", "Engineering Mathematics II", "3", "C", topics=[
    ("Ordinary differential equations: theory and applications", ["mathematics/06-calculus/05-ode/01-what-differential-equations-are"]),
    ("Methods of solution for first-order ODEs", ["mathematics/06-calculus/05-ode/02-first-order-odes-1"]),
    ("Second-order differential equations", ["mathematics/06-calculus/05-ode/04-higher-order-linear-equations"]),
    ("Solving ODEs numerically", ["mathematics/07-applied-and-computational/01-numerical-methods/11-ordinary-differential-equations"]),
    ("Vectors and vector-valued functions", ["mathematics/06-calculus/07-vector-calculus/01-vector-functions"]),
    ("Line integrals", ["mathematics/06-calculus/07-vector-calculus/03-line-integrals"]),
    ("Multiple integrals and their applications", ["mathematics/06-calculus/04-calculus-3/02-multiple-integrals"]),
    ("Functions of a complex variable: limits and continuity", ["mathematics/06-calculus/09-complex-analysis/01-complex-functions"]),
    ("Derivatives and the Cauchy-Riemann equations", ["mathematics/06-calculus/09-complex-analysis/02-the-cauchy-riemann-equations"]),
    ("Differentiating integrals", ["mathematics/06-calculus/04-calculus-3/07-differentiation-under-the-integral-sign"]),
    ("Harmonic functions", ["mathematics/06-calculus/09-complex-analysis/03-analytic-functions"]),
    ("Conformal mapping and its applications", ["mathematics/06-calculus/09-complex-analysis/05-conformal-mapping"]),
    ("Complex integration and Cauchy's integral theorem and formula", ["mathematics/06-calculus/09-complex-analysis/07-cauchys-theorem-and-integral-formula"]),
    ("Special functions", NW),
  ]),
  C(200, 2, "GET 299", "SIWES I: Student Work Experience Scheme", "3", "C", units_note="9 weeks, credited in the 400 Level second semester",
    note="Eight to ten weeks of practical work in the long vacation after 200 Level, in a workshop, an industrial production facility, a construction site or a suitable centre in the university. Students get hands-on work in workshop safety and ethics, maintaining tools and machines, welding, fabrication and foundry, making simple devices, and electrical wiring and installation."),
  C(200, 2, "LAG-GET 204", "Student Workshop Practice", "2", "C", topics=[
    ("Safety systems in engineering practice and in each workshop", ["engineering-design-and-prototyping/32-safety-and-risk"]),
    ("Measuring tools: rules, protractors, micrometers, vernier calipers and angle blocks", NW),
    ("Hand tools in the fitting shop and the wood shop", NW),
    ("Oxy-acetylene welding", NW),
    ("Machine shop machines and power tools: sketching and labelling them", NW),
    ("Projects on the power saw, lathe, shaping machine and milling machine", ["engineering-design-and-prototyping/34-manufacturing-processes"]),
  ]),
  C(200, 2, "LAG-SSG 252", "Introduction to Numerical Methods", "2", "C", topics=[
    ("Why numerical methods; basic concepts", ["mathematics/07-applied-and-computational/01-numerical-methods/01-why-numerical-methods"]),
    ("Errors, their propagation and round-off", ["mathematics/07-applied-and-computational/01-numerical-methods/02-floating-point-and-error"]),
    ("Solving non-linear equations: bisection, Newton-Raphson and secant methods", ["mathematics/07-applied-and-computational/01-numerical-methods/03-root-finding"]),
    ("Interpolation and polynomial approximation: Lagrange and least squares", ["mathematics/07-applied-and-computational/01-numerical-methods/08-interpolation-and-approximation"]),
    ("Newton's divided difference interpolation", ["mathematics/07-applied-and-computational/01-numerical-methods/09-newtons-divided-difference-interpolation"]),
    ("Finite difference approximations and numerical differentiation", ["mathematics/07-applied-and-computational/01-numerical-methods/06-finite-difference-operators"]),
    ("Numerical integration: Newton-Cotes formulas and Gaussian quadrature", ["mathematics/07-applied-and-computational/01-numerical-methods/10-numerical-integration/02-quadrature-rules"]),
    ("Numerical solution of ODEs: Euler, Runge-Kutta and predictor-corrector methods", ["mathematics/07-applied-and-computational/01-numerical-methods/11-ordinary-differential-equations"]),
    ("Numerical solution of PDEs: finite difference methods", ["mathematics/07-applied-and-computational/01-numerical-methods/12-partial-differential-equations"]),
    ("Finite element methods", ["finite-element-method/index"]),
    ("Stopping criteria, stability and convergence", ["mathematics/07-applied-and-computational/01-numerical-methods/03-root-finding"]),
    ("Programming numerical methods in MATLAB", ["languages/11-matlab/03-programming-in-matlab"]),
  ]),
  # ---------------- 300 Level, first semester ----------------
  C(300, 1, "GET 301", "Engineering Mathematics III", "3", "C", topics=[
    ("Matrices, determinants and inverses", ["mathematics/04-linear-algebra/01-matrices-and-determinants/01-matrices-and-determinants"]),
    ("The theory of linear equations", ["mathematics/04-linear-algebra/03-systems-of-linear-equations/01-gaussian-elimination"]),
    ("Eigenvalues and eigenvectors", ["mathematics/04-linear-algebra/06-eigenvalues/01-eigenvalues-and-eigenvectors"]),
    ("Analytical and solid geometry", ["mathematics/03-geometry-trigonometry/07-analytic-geometry-3d/01-lines-and-planes"]),
    ("Coordinate transformations", ["mathematics/04-linear-algebra/05-linear-transformations/01-linear-transformations"]),
    ("Polar, cylindrical and spherical coordinates", NW),
    ("Functions of several variables", ["mathematics/06-calculus/04-calculus-3/01-partial-derivatives"]),
    ("Double and triple integrals", ["mathematics/06-calculus/04-calculus-3/02-multiple-integrals"]),
    ("Differentiating and integrating vectors", ["mathematics/06-calculus/07-vector-calculus/01-vector-functions"]),
    ("Gradient, flux and curl", ["mathematics/06-calculus/07-vector-calculus/02-vector-fields-divergence-and-curl"]),
    ("Line and surface integrals", ["mathematics/06-calculus/07-vector-calculus/03-line-integrals"]),
    ("Gauss's, Green's and Stokes' theorems", NW),
    ("Single-valued, multivalued and analytic functions", ["mathematics/06-calculus/09-complex-analysis/03-analytic-functions"]),
    ("The Cauchy-Riemann equations", ["mathematics/06-calculus/09-complex-analysis/02-the-cauchy-riemann-equations"]),
    ("Singularities and zeros", ["mathematics/06-calculus/09-complex-analysis/08-taylor-and-laurent-series"]),
    ("Contour integration and Cauchy's integral theorems", ["mathematics/06-calculus/09-complex-analysis/07-cauchys-theorem-and-integral-formula"]),
    ("The bilinear transformation", ["mathematics/06-calculus/09-complex-analysis/04-mapping-by-elementary-functions"]),
  ]),
  C(300, 1, "GET 305", "Engineering Statistics and Data Analytics", "3", "C", topics=[
    ("Descriptive statistics: frequency distributions, central tendency, variance and percentiles", ["mathematics/05-probability-statistics/01-descriptive-statistics/01-descriptive-statistics"]),
    ("Populations and samples", ["mathematics/05-probability-statistics/02-dispersion-and-cumulative-frequency/01-dispersion"]),
    ("Probability", ["mathematics/05-probability-statistics/03-probability/01-probability"]),
    ("The binomial, Poisson, hypergeometric and normal distributions", ["mathematics/05-probability-statistics/04-random-variables-and-distributions/01-distributions"]),
    ("Statistical inference: intervals, hypothesis tests and significance", ["mathematics/05-probability-statistics/05-inference-and-estimation/01-inference"]),
    ("Regression and correlation", ["mathematics/05-probability-statistics/05-inference-and-estimation/02-regression-analysis"]),
    ("Big data analytics and cloud computing", ["data-engineering/01-what-data-engineering-is"]),
    ("The R language: R as a calculator, vectors, matrices, factors and data frames", ["languages/12-r/01-introduction-to-r"]),
    ("R control structures, functions and the apply family", NW),
    ("Statistical modelling and inference in R", ["languages/12-r/04-modelling-real-data"]),
  ]),
  C(300, 1, "GET 307", "Introduction to Artificial Intelligence, Machine Learning and Convergent Technologies", "3", "C", topics=[
    ("Human and artificial intelligence", ["artificial-intelligence/01-foundations/01-what-ai-is"]),
    ("Paradigms of artificial and computational intelligence", ["artificial-intelligence/01-foundations/03-the-four-approaches-to-ai"]),
    ("Search algorithms", ["artificial-intelligence/02-uninformed-search/01-what-search-is"]),
    ("Logic and the mathematical foundations of AI", ["artificial-intelligence/06-logic-and-knowledge/02-the-case-for-logic"]),
    ("Knowledge representation and elicitation", ["artificial-intelligence/06-logic-and-knowledge/01-representing-knowledge"]),
    ("Expert systems and automated reasoning", ["artificial-intelligence/06-logic-and-knowledge/08-implementing-expert-systems"]),
    ("Machine learning", ["machine-learning/01-foundations-of-ml/02-what-is-a-model"]),
    ("Nature-inspired algorithms", ["artificial-intelligence/03-heuristic-search/11-genetic-algorithms"]),
    ("Pattern recognition", ["machine-learning/06-classical-ml/32-pattern-recognition-1"]),
    ("Understanding natural language", ["machine-learning/10-sequence-models-and-nlp/01-nlp-and-embeddings"]),
    ("Neural networks and deep learning", ["machine-learning/08-deep-learning/01-neural-network-fundamentals-1"]),
    ("Python AI libraries", ["machine-learning/01-foundations-of-ml/09-the-ml-toolkit/index"]),
    ("Distributed systems", ["architecture/04-distributed-systems/01-what-makes-distributed-systems-hard"]),
    ("Data and information security", ["cybersecurity/01-fundamentals/01-what-is-cybersecurity"]),
    ("Intelligent web technologies", NW),
    ("Convergent technologies and their engineering applications", NW),
  ]),
  C(300, 1, "SSG 321", "Continuum Mechanics I", "2", "E", prereq="GET 301, GET 302", topics=[
    ("Linear independence, basis vectors and dimension", ["mathematics/04-linear-algebra/04-vector-spaces/01-vector-spaces"]),
    ("Index notation and tensors: the summation convention, products, tensors as linear transformations, invariants and decompositions", ["continuum-mechanics/02-index-notation-and-tensors"]),
    ("Cartesian and curvilinear orthogonal coordinates", NW),
    ("Differentiating vectors and tensors: gradient, divergence and curl", ["mathematics/06-calculus/07-vector-calculus/02-vector-fields-divergence-and-curl"]),
    ("The integral theorems of Stokes and Gauss", NW),
    ("The laws of thermodynamics for continua", ["continuum-mechanics/06-conservation-laws"]),
    ("Symbolic algebra and computed illustrations", ["languages/11-matlab/07-symbolic-maths"]),
  ]),
  C(300, 1, "LAG-GET 351", "Engineering Economics", "3", "C", topics=[
    ("Engineering economics and economic decision making", ["engineering-economics/01-introduction-to-engineering-economics"]),
    ("Simple and compound interest and the time value of money", ["engineering-economics/04-time-value-of-money-1"]),
    ("Cost estimation: time series, subjective and cost engineering techniques", ["engineering-economics/19-cost-estimation-1"]),
    ("Cash-flow analysis: the interest factors", ["engineering-economics/06-interest-factors-1"]),
    ("Arithmetic and geometric gradient series", ["engineering-economics/07-interest-factors-2"]),
    ("Capitalised cost and nominal and effective interest", ["engineering-economics/08-nominal-and-effective-interest"]),
    ("Comparing alternatives: present worth", ["engineering-economics/11-comparing-alternatives-1"]),
    ("Comparing alternatives: annual worth", ["engineering-economics/12-comparing-alternatives-2"]),
    ("Comparing alternatives: internal and external rate of return", ["engineering-economics/13-comparing-alternatives-3"]),
    ("Comparing alternatives: benefit/cost ratio", ["engineering-economics/14-comparing-alternatives-4"]),
    ("Replacement and retention analysis: economic service life", NW),
    ("Depreciation and depletion", ["engineering-economics/15-depreciation-1"]),
    ("Inflation", ["engineering-economics/09-inflation-1"]),
    ("After-tax economic analysis", NW),
    ("Decisions under risk and uncertainty", ["engineering-economics/22-risk-and-uncertainty-1"]),
    ("Sensitivity analysis", ["engineering-economics/25-sensitivity-analysis"]),
    ("Software for engineering economic analysis", NW),
  ]),
  C(300, 1, "LAG-SSG 351", "Algorithms and Data Structures", "2", "C", topics=[
    ("Elementary algorithms and flowcharts", ["dsa/01-loops-and-what-they-cost"]),
    ("Ordered lists", ["dsa/02-data-structures/01-arrays"]),
    ("Sparse matrices", ["dsa/02-data-structures/11-sparse-matrices"]),
    ("Stacks, queues and deques", ["dsa/02-data-structures/05-stacks-and-queues"]),
    ("Trees", ["dsa/02-data-structures/06-trees/01-trees"]),
    ("Graphs", ["dsa/02-data-structures/09-graphs/01-what-a-graph-is"]),
    ("Sorting", ["dsa/03-algorithms/05-sorting/02-elementary-sorts"]),
    ("Implementing data structures with objects", ["programming-fundamentals/13-objects-and-classes"]),
    ("Polymorphism and late binding", ["languages/05-cpp/06-inheritance-and-virtual-dispatch"]),
    ("Generics and templates", ["languages/05-cpp/08-templates-and-concepts"]),
    ("Iterators and enumerators", ["languages/05-cpp/10-iterators-and-algorithms"]),
    ("Code reuse and standard libraries", ["languages/05-cpp/09-the-stl-containers"]),
    ("File I/O", ["languages/06-python/15-files-and-io"]),
    ("Record formats, blocking and deblocking", ["os/09-record-formats-and-blocking"]),
    ("Applications to databases", ["databases/index"]),
    ("Applications to AI", ["artificial-intelligence/02-uninformed-search/01-what-search-is"]),
  ]),
  C(300, 1, "LAG-SSG 353", "Introductory Robotic Systems", "2", "C", topics=[
    ("What robotics is; industrial, mobile, service, serial and parallel robots", ["robotics/01-what-robotics-actually-is"]),
    ("Robot sensors", ["robotics/02-sensors-and-perception"]),
    ("Robot actuators", ["robotics/03-actuators-and-motion"]),
    ("Rigid motion, homogeneous transformations, unit quaternions and the product of exponentials", ["robotics/05-rigid-body-transforms"]),
    ("Joints, degrees of freedom, D-H parameters and forward kinematics", ["robotics/06-forward-kinematics-and-dh-parameters"]),
    ("Inverse kinematics, arm configuration, task and joint space", ["robotics/08-inverse-kinematics"]),
    ("The manipulator Jacobian, singularities and manipulability", ["robotics/07-jacobians-and-singularities"]),
    ("Path and trajectory planning", ["robotics/13-motion-planning"]),
    ("Robotics middleware: ROS, YARP, OROCOS and Microsoft RDS", ["robotics/16-ros-and-robot-software"]),
    ("Open-source projects with basic sensors and actuators", ["robotics/04-robot-manufacturers-and-kits"]),
  ]),
  C(300, 1, "LAG-SSG 355", "Operations Research I", "2", "C", topics=[
    ("What operations research is", ["operations-research/01-what-operations-research-is"]),
    ("Linear programming models", ["operations-research/02-formulating-linear-programs"]),
    ("Solving linear programs graphically", ["operations-research/03-the-geometry-of-linear-programs"]),
    ("The primal simplex method", ["operations-research/04-the-simplex-method"]),
    ("Duality", ["operations-research/05-duality-and-sensitivity"]),
    ("Transportation, trans-shipment and assignment problems", ["operations-research/06-network-models"]),
    ("Excel, Excel add-ins and MATLAB for operations research", NW),
  ]),
  C(300, 1, "LAG-SSG 357", "Introduction to Industrial Engineering", "2", "C", topics=[
    ("What industrial engineering is and its domain areas", NW),
    ("Production systems", ["manufacturing-systems-automation/01-what-manufacturing-systems-automation-is"]),
    ("Production planning and control", ["production-planning-and-inventory-control/01-inventory-in-manufacturing-and-distribution"]),
    ("Total quality management", ["statistical-quality-control/01-what-statistical-quality-control-is"]),
    ("Logistics and supply chain management", NW),
    ("Human factors and ergonomics", ["human-factors-and-ergonomics/01-what-ergonomics-is"]),
    ("Project management", ["planning-and-scheduling/01-what-a-project-is"]),
    ("Facilities and layout design", ["facility-planning/01-what-facility-planning-is"]),
    ("Maintenance management", ["reliability-engineering/08-maintenance-management"]),
    ("Information systems and operations management", ["operations-research/16-decision-support-systems"]),
  ]),
  C(300, 1, "LAG-SSG 359", "Introduction to Energy Engineering", "2", "C", topics=[
    ("Energy systems fundamentals: sources, conversion, efficiency, sustainability and conservation", NW),
    ("Modelling energy systems: specifications, constraints and mathematical models", NW),
    ("Simulation tools and exercises with real data", NW),
    ("Integrating renewable energy: the point of common coupling, voltage and frequency control", NW),
    ("Integration challenges: voltage dips, harmonics and distortion", NW),
    ("Emerging energy technologies and smart grids", NW),
  ]),
  # ---------------- 300 Level, second semester ----------------
  C(300, 2, "ENT 312", "Venture Creation", "2", "C", topics=[
    ("Opportunity identification: scanning, market gaps and research", NW),
    ("New business development and business planning", NW),
    ("Entrepreneurial finance", NW),
    ("Entrepreneurial marketing and e-commerce models", NW),
    ("Small and family business management, leadership and book-keeping", NW),
    ("Negotiation and business communication", NW),
    ("Opportunity discovery: idea generation and pitching", NW),
    ("Technological solutions and digital business strategies", NW),
  ]),
  C(300, 2, "GST 312", "Peace and Conflict Resolution", "2", "C", topics=[
    ("Peace, conflict and security in a multi-ethnic nation", NW),
    ("Causes and types of conflict, with case studies", NW),
    ("Peace building and approaches to conflict management", NW),
    ("Social justice and the Nigerian legal system", NW),
    ("Insurgency and terrorism", NW),
    ("Peace mediation, peace keeping and alternative dispute resolution", NW),
    ("International organisations in conflict resolution: the UN, the African Union and ECOWAS", NW),
    ("The media and traditional institutions in peace building", NW),
    ("Managing post-conflict situations: refugees, IDPs and NGOs", NW),
  ]),
  C(300, 2, "GET 302", "Engineering Mathematics IV", "3", "C", topics=[
    ("Series solutions of second-order equations with variable coefficients", ["mathematics/06-calculus/05-ode/10-power-series-methods"]),
    ("Bessel and Legendre equations", NW),
    ("Sturm-Liouville boundary value problems and eigenvalue problems", ["mathematics/06-calculus/06-pde/01-boundary-value-problems"]),
    ("Separation of variables in two and three dimensions", ["mathematics/06-calculus/06-pde/02-separation-of-variables"]),
    ("Operational methods for PDEs and linear integral equations", NW),
    ("Integral transforms: Fourier and Laplace", ["mathematics/06-calculus/10-fourier-and-transforms/04-the-laplace-transform"]),
    ("Inverse transforms", ["mathematics/06-calculus/10-fourier-and-transforms/06-inverse-transforms-and-the-bromwich-integral"]),
    ("Mellin, Hankel and Hilbert transforms", NW),
    ("Convolution integrals", ["mathematics/06-calculus/10-fourier-and-transforms/05-the-convolution-theorem"]),
    ("The calculus of finite differences and interpolation formulae", ["mathematics/07-applied-and-computational/01-numerical-methods/06-finite-difference-operators"]),
    ("Finite difference equations", ["mathematics/07-applied-and-computational/01-numerical-methods/07-difference-equations"]),
    ("Runge-Kutta and other methods for ODEs", ["mathematics/07-applied-and-computational/01-numerical-methods/11-ordinary-differential-equations"]),
    ("Numerical methods for PDEs", ["mathematics/07-applied-and-computational/01-numerical-methods/12-partial-differential-equations"]),
    ("Numerical integration and differentiation", ["mathematics/07-applied-and-computational/01-numerical-methods/10-numerical-integration/02-quadrature-rules"]),
  ]),
  C(300, 2, "GET 304", "Technical Writing and Communication (Including Seminar Presentation)", "3", "C", topics=[
    ("Common pitfalls and the principles of clear writing", ["english-writing/01-what-good-writing-is"]),
    ("Punctuation and capitalisation", ["english-writing/11-capitals-numbers-and-abbreviations"]),
    ("Units of grammar, tenses and verb agreement", ["english-writing/05-concord-2"]),
    ("Active and passive sentences; lexis, structure and the Fog Index", ["english-writing/12-sentence-length-and-structure"]),
    ("Figures of speech", NW),
    ("Types and goals of communication; interpersonal communication", NW),
    ("Technical report writing", ["research/23-technical-reports"]),
    ("Business correspondence: reports, proposals, letters, memos and emails", ["english-writing/18-emails-and-formal-letters"]),
    ("Project and research proposals", ["research/04-research-questions-and-hypotheses-1"]),
    ("Research reports and publishable papers", ["research/11-anatomy-of-a-paper"]),
    ("Data, tables, figures and equations in a report", ["research/13-figures-tables-and-presenting-data-1"]),
    ("References", ["research/16-citations-referencing-and-tools"]),
    ("Presentation skills and visual aids", ["research/20-presenting-and-defending"]),
    ("Intellectual property in research reports", ["research/10-research-ethics-and-integrity"]),
    ("Case studies of engineering designs, proposals and failures", ["engineering-design-and-prototyping/03-case-studies"]),
  ]),
  C(300, 2, "GET 306", "Renewable Energy Systems and Technology", "3", "C", topics=[
    ("Energy systems in Nigeria and the world: resources and extraction", NW),
    ("Energy conversion systems and end-use technologies", NW),
    ("Fossil fuel cycles: oil, gas and synthetic fuels", NW),
    ("Nuclear energy: fission and fusion", NW),
    ("Renewable energy: solar, biomass, wind, hydro and geothermal", NW),
    ("Energy storage, transmission and conservation", NW),
    ("Energy mixes in engineering, economic and social context", NW),
    ("Sustainable energy and sustainable development", ["engineering-materials-and-the-environment/12-materials-and-the-environment"]),
  ]),
  C(300, 2, "GET 399", "SIWES II: Students Work Experience Scheme II", "4", "C", units_note="12 weeks, credited in the 400 Level second semester",
    note="Twelve weeks of work experience in industry in the long vacation after 300 Level, ending with a written report ([[research/24-siwes-and-internship-reports|how to write it]]). The activities include welding and fabrication, automobile repairs, lathe and milling operations, machine tool maintenance, furniture making, and mechanical design with CAD tools such as SolidWorks."),
  C(300, 2, "EEG 302", "Measurements and Instrumentations", "2", "C", topics=[
    ("Why measurement matters; the measurement system block diagram", ["mechatronics/05-sensors-and-transducers"]),
    ("Static and dynamic characteristics of instruments", ["mechatronics/06-sensor-performance-characteristics"]),
    ("Types of error: gross, systematic, random and dynamic", ["mechatronics/08-measurement-uncertainty"]),
    ("Meters: PMMC, DC voltmeters and ammeters, range extension and RMS voltmeters", NW),
    ("Electronic voltmeters and digital multimeters", NW),
    ("Potentiometers and the Q-meter", NW),
    ("DC and AC bridges: Wheatstone, Kelvin, Maxwell, Schering and Wien", NW),
    ("Signal, wave, harmonic distortion and spectrum analysers", ["digital-signal-processing/06-spectral-analysis"]),
    ("Oscilloscopes: CRT, dual beam, dual trace, digital storage, Lissajous patterns", NW),
    ("Transducers and their classification", ["mechatronics/07-choosing-and-classifying-sensors"]),
    ("Resistive transducers: potentiometers and strain gauges", ["continuum-mechanics/04-strain-measures"]),
    ("Capacitive and inductive transducers; the LVDT", NW),
    ("Temperature transducers: thermocouples, thermistors and RTDs", ["mechatronics/09-measuring-temperature"]),
    ("Piezoelectric transducers", ["mechatronics/10-measuring-vibration-and-acceleration"]),
    ("Light transducers: photovoltaic cells and LDRs", NW),
  ]),
  C(300, 2, "SSG 322", "Control Theory I", "2", "E", topics=[
    ("Dynamic systems", ["control-theory/01-what-control-theory-is-1"]),
    ("Time-domain and frequency-domain modelling; transfer functions", ["control-theory/03-modelling-1"]),
    ("State-space representation and the matrix exponential", ["control-theory/33-state-space-1"]),
    ("Response analysis of second-order systems", ["control-theory/14-time-response-1"]),
    ("Routh's method for BIBO stability", ["control-theory/16-stability-1"]),
    ("Steady-state error and feedback design", ["control-theory/18-steady-state-error-1"]),
    ("Discrete-time analysis for digital control", ["control-theory/48-digital-control-1"]),
  ]),
  C(300, 2, "LAG-SSG 352", "Rigid Body Dynamics", "2", "C", unlisted=True, topics=[
    ("Particle dynamics: the three-dimensional projectile and moving axes", ["rigid-body-dynamics/05-particle-dynamics-and-moving-axes"]),
    ("Motion in a general electromagnetic field", ["rigid-body-dynamics/06-motion-in-an-electromagnetic-field"]),
    ("Rigid body dynamics and the key theorems", ["rigid-body-dynamics/07-rigid-bodies-and-the-key-theorems"]),
    ("Moments and products of inertia", ["rigid-body-dynamics/08-moments-and-products-of-inertia"]),
    ("The inertia tensor", ["rigid-body-dynamics/09-the-inertia-tensor"]),
    ("Angular velocity and angular momentum", ["rigid-body-dynamics/10-angular-velocity-and-angular-momentum"]),
    ("Systems of particles and the rate of change of angular momentum", ["rigid-body-dynamics/11-systems-of-particles-and-rigid-bodies"]),
    ("Rolling", ["rigid-body-dynamics/13-rolling"]),
    ("Spinning tops and gyrostats", ["rigid-body-dynamics/15-spinning-tops-and-gyrostats"]),
    ("Lagrange's equations and their applications", ["mechatronics/35-robot-dynamics"]),
  ]),
  C(300, 2, "LAG-SSG 356", "Operations Research II", "2", "C", unlisted=True, topics=[
    ("Integer programming", ["operations-research/07-integer-programming"]),
    ("Dynamic programming", ["operations-research/08-dynamic-programming"]),
    ("Network problems: shortest route and maximum flow", ["operations-research/06-network-models"]),
    ("Minimum spanning trees", ["dsa/02-data-structures/09-graphs/05-minimum-spanning-trees"]),
    ("The travelling salesperson problem", ["operations-research/13-heuristics-and-metaheuristics"]),
    ("Non-linear programming: direct search", ["operations-research/10-direct-search-and-the-complex-method"]),
    ("Non-linear programming: gradient methods", ["mathematics/07-applied-and-computational/01-numerical-methods/13-numerical-optimisation"]),
    ("Principal minors and the Hessian method", NW),
    ("The Lagrange and Karush-Kuhn-Tucker methods", NW),
    ("Quadratic and geometric programming", NW),
    ("Excel, Excel add-ins and MATLAB for optimisation", NW),
  ]),
  # ---------------- 400 Level, first semester ----------------
  C(400, 1, "SSG 415", "Mechatronics and Robotics", "2", "E", topics=[
    ("Mechatronics, robotics and measurement systems", ["mechatronics/01-what-mechatronics-is"]),
    ("Designing and developing simple mechatronic and robotic systems", ["mechatronics/03-the-mechatronic-design-process"]),
    ("Analysing and designing a sensor system", ["mechatronics/12-designing-a-sensor-system"]),
    ("Solenoids and relays", ["mechatronics/24-solenoids-and-relays"]),
    ("Motors", ["robotics/03-actuators-and-motion"]),
    ("Pneumatics", ["mechatronics/25-hydraulic-and-pneumatic-actuators"]),
    ("Smart actuators", ["mechatronics/26-smart-actuators"]),
    ("Analysing and designing an actuator system", ["mechatronics/27-designing-an-actuator-system"]),
    ("Kinematics of parallel manipulators: the Stewart-Gough platform", ["mechatronics/34-parallel-manipulators"]),
    ("Differential kinematics: the Jacobian and singularities", ["robotics/07-jacobians-and-singularities"]),
    ("Dynamics of serial manipulators: Lagrangian and Newton-Euler formulations", ["mechatronics/35-robot-dynamics"]),
    ("Forward dynamics of open chains", ["robotics/09-dynamics"]),
    ("Trajectory generation: pick and place, continuous path", ["robotics/13-motion-planning"]),
    ("Polynomial, trigonometric and blended trajectories; double-S velocity profiles", NW),
    ("Trajectory optimisation", NW),
    ("Autonomous mobile robots: locomotion, kinematics and perception", ["robotics/15-localisation-and-slam"]),
  ]),
  C(400, 1, "SSG 431", "Continuum Mechanics II", "2", "E", prereq="SSG 321", topics=[
    ("Referential and spatial descriptions of deformation and motion", ["continuum-mechanics/03-kinematics-of-deformation"]),
    ("The deformation gradient, the polar decomposition and measures of shape change", ["continuum-mechanics/04-strain-measures"]),
    ("Material and spatial time derivatives and gradients", NW),
    ("The Leibniz-Reynolds transport theorem", ["continuum-mechanics/14-conservation-laws-for-a-control-volume"]),
    ("Stress: Cauchy's lemma and Cauchy's stress law", ["continuum-mechanics/05-stress"]),
    ("Balance laws of mass, momentum and energy; heat flow and the second law", ["continuum-mechanics/06-conservation-laws"]),
    ("Constitutive modelling", ["continuum-mechanics/07-constitutive-models"]),
  ]),
  C(400, 1, "SSG 433", "Introduction to Microelectromechanical Systems", "2", "E", prereq="SSG 350, SSG 321 (co-requisite SSG 438)", topics=[
    ("What MEMS are; MEMS in radio-frequency, optical and biomedical devices", NW),
    ("MEMS building blocks: cantilever and clamped-clamped beams", ["continuum-mechanics/09-beams-and-structures"]),
    ("Mechanical, thermal and electrostatic actuation", NW),
    ("Thin-film fabrication: deposition, lithography, etching and release", NW),
    ("MEMS in circuits: switches, capacitors and resonators", NW),
  ]),
  C(400, 1, "SSG 435", "Control Systems & Applications", "3", "E", topics=[
    ("Optimum systems control problems in engineering", ["control-theory/42-optimal-control-1"]),
    ("The calculus of extrema and single-stage decisions", ["mathematics/06-calculus/04-calculus-3/03-optimization"]),
    ("The minimum time, minimum fuel and minimum energy policies", ["control-theory/43-optimal-control-2"]),
    ("The variational calculus and continuous optimal control", ["control-theory/45-optimal-control-4"]),
    ("Designing linear quadratic regulators", ["control-theory/46-lqr"]),
    ("The maximum principle and Hamilton-Jacobi theory", ["control-theory/44-optimal-control-3"]),
    ("State estimation and linear filters", ["control-theory/41-kalman-filter"]),
    ("Applied optimum control examples", ["control-theory/47-lqg-and-mpc"]),
  ]),
  C(400, 1, "LAG-SSG 463", "Bio-Inspired Computing", "3", "C", topics=[
    ("Systemic concepts: emergence and self-organisation", ["bio-inspired-computing/01-what-bio-inspired-computing-is"]),
    ("Embodiment", ["bio-inspired-computing/02-embodiment"]),
    ("Cooperative phenomena in nature", ["machine-learning/11-other-architectures/04-self-organising-systems-1"]),
    ("Genetic algorithms", ["artificial-intelligence/03-heuristic-search/11-genetic-algorithms"]),
    ("Swarm intelligence and particle swarm optimisation", NW),
    ("Ant colony optimisation", ["machine-learning/11-other-architectures/06-self-organising-systems-3"]),
    ("Teaching-learning-based optimisation (TLBO)", NW),
    ("Biological neural networks", ["bio-inspired-computing/03-biological-neural-networks"]),
    ("Artificial neural networks", ["machine-learning/08-deep-learning/01-neural-network-fundamentals-1"]),
    ("Applications: clustering and dimensionality reduction", ["machine-learning/06-classical-ml/30-dimensionality-reduction-pca"]),
    ("Programming bio-inspired algorithms in Python, Go or Java", NW),
  ]),
  C(400, 1, "LAG-SSG 451", "Multi-physical Simulations", "3", "E", options=[1], topics=[
    ("Tensor analysis and notation", ["continuum-mechanics/02-index-notation-and-tensors"]),
    ("Partial differential equations and boundary conditions", ["mathematics/06-calculus/06-pde/01-boundary-value-problems"]),
    ("Simplifying problems by symmetry of constitution and loading", NW),
    ("Mechanics: stress and strain analysis", ["continuum-mechanics/05-stress"]),
    ("Thermal: heat transfer", ["finite-element-method/08-fea-of-heat-transfer"]),
    ("Thermo-mechanics: thermal stress and strain", NW),
    ("Fluid dynamics and pore-water movement", ["continuum-mechanics/11-viscous-fluids-and-navier-stokes"]),
    ("Electrodynamics and waves", ["mathematics/06-calculus/06-pde/04-maxwells-equations"]),
    ("Plasticity, rheology and biomechanics", NW),
    ("Commercial software and virtual laboratories", ["finite-element-method/09-nastran"]),
  ]),
  C(400, 1, "LAG-SSG 455", "Tissue Mechanics & Orthopaedic Biomechanics", "3", "E", options=[1], topics=[
    ("The structure and function of cells; the hierarchy of tissues", NW),
    ("Musculoskeletal anatomy; muscle and joint loads", NW),
    ("Muscle mechanics and mechanical models of tissue", NW),
    ("Large deformation kinematics and sources of non-linearity", ["continuum-mechanics/10-finite-deformation"]),
    ("Conservation of mass, momentum and energy; the governing equations", ["continuum-mechanics/06-conservation-laws"]),
    ("Constitutive models, material symmetry and anisotropy", ["continuum-mechanics/07-constitutive-models"]),
    ("Biomaterials, tissue replacement and fracture fixation", NW),
  ]),
  C(400, 1, "LAG-SSG 457", "Dynamics of Multi-body Systems", "3", "E", options=[1], topics=[
    ("Kinematics and dynamics of points and rigid bodies", ["rigid-body-dynamics/07-rigid-bodies-and-the-key-theorems"]),
    ("Formulating and parametrising rotations", ["robotics/05-rigid-body-transforms"]),
    ("Equations of motion: Newton-Euler and D'Alembert-Lagrange", ["mechatronics/35-robot-dynamics"]),
    ("Variational principles: Gauss and Hamilton", ["mathematics/06-calculus/04-calculus-3/08-calculus-of-variations"]),
    ("Kinematic constraints, quasi-coordinates, holonomic and non-holonomic constraints", NW),
    ("Coordinate sets: minimal, redundant and unconstrained", NW),
    ("Time integration of ODEs and differential-algebraic equations", ["mathematics/07-applied-and-computational/01-numerical-methods/11-ordinary-differential-equations"]),
    ("Flexible bodies: the floating frame of reference, beam models and ANCF", NW),
    ("Multi-field, smooth and non-smooth problems; software and parallelisation", NW),
    ("Applications: helicopters, landing gear and aerodynamic control surfaces", NW),
  ]),
  C(400, 1, "LAG-SSG 453", "Reinforcement Learning", "3", "E", options=[2], topics=[
    ("What reinforcement learning is: its approaches, Q-learning and epsilon-greedy exploration", ["machine-learning/11-other-architectures/03-reinforcement-learning"]),
    ("Markov decision processes, policies, value functions and the Bellman equation", NW),
    ("Multi-armed bandits: UCB and Thompson sampling", NW),
    ("Monte Carlo methods: on-policy and off-policy", NW),
    ("Temporal-difference learning: SARSA and expected SARSA", NW),
    ("Function approximation and deep reinforcement learning", NW),
    ("Policy gradient methods", NW),
    ("Multi-agent reinforcement learning: Markov games and Nash equilibrium", NW),
    ("Advanced topics: transfer, inverse and adversarial reinforcement learning", NW),
  ]),
  C(400, 1, "LAG-SSG 465", "Systems Simulation", "3", "E", options=[2, 3, 4, 5], units_note="2 in the Artificial Intelligence and Machine Learning option", topics=[
    ("What simulation is and its scope", ["systems-simulation/01-what-simulation-is"]),
    ("Models and simulation", ["systems-simulation/06-types-and-components-of-simulation-models"]),
    ("Random number generation", ["systems-simulation/16-random-numbers-1"]),
    ("Monte Carlo simulation", ["systems-simulation/22-monte-carlo-simulation"]),
    ("Discrete-event simulation", ["systems-simulation/09-discrete-event-simulation"]),
    ("Simulating queueing systems", ["systems-simulation/10-queueing-systems-1"]),
    ("Building simulation models", ["systems-simulation/25-model-building-1"]),
    ("Designing simulation experiments", ["systems-simulation/07-the-simulation-study-1"]),
    ("Simulation languages: GPSS", ["systems-simulation/23-gpss-1"]),
    ("Simulation with ARENA", ["systems-simulation/35-arena-1"]),
    ("Simulation with AnyLogic", NW),
    ("Model validation", ["systems-simulation/31-verification-and-validation-1"]),
    ("Analysing simulation data", ["systems-simulation/34-output-analysis"]),
    ("Simulating continuous systems", ["systems-simulation/45-simulating-continuous-systems"]),
  ]),
  C(400, 1, "CPE 401", "Microprocessors and Embedded Systems", "3", "E", options=[2, 4], topics=[
    ("A basic microprocessor system: CPU, memory, I/O and buses", ["computer-architecture/01-what-architecture-is"]),
    ("The fetch and execute cycle", ["computer-architecture/06-the-datapath"]),
    ("Typical 8-bit and 16-bit microprocessors (Intel and Motorola)", NW),
    ("The programming model: registers, memory and addressing modes", ["computer-architecture/03-instruction-sets"]),
    ("Interrupts: vectors, external, single and multiple interrupts", ["os/11-syscalls-interrupts-and-the-abi"]),
    ("Protected mode: memory management, address translation, descriptor and page tables", ["os/04-virtual-memory"]),
    ("Memory interfacing and address decoding", NW),
    ("I/O interfacing: memory-mapped and isolated I/O, bus timing", NW),
    ("Peripheral interfacing: PPI/PIA, USART/UART, DMA, timers and counters", ["hardware/05-communication-protocols"]),
    ("Assembly language programming", ["computer-architecture/04-assembly"]),
    ("Microcontrollers and embedded systems", ["hardware/04-microcontrollers"]),
  ]),
  C(400, 1, "LAG-SSG 467", "Statistical Quality Control", "3", "E", options=[3], topics=[
    ("Quality and quality improvement", ["statistical-quality-control/01-what-statistical-quality-control-is"]),
    ("Modelling process quality", ["statistical-quality-control/02-modelling-process-quality"]),
    ("The methods and philosophy of statistical process control", ["statistical-quality-control/03-statistical-process-control"]),
    ("Control charts", ["statistical-quality-control/04-control-charts-1"]),
    ("Process and measurement system capability", ["statistical-quality-control/06-process-capability"]),
    ("Multivariate process monitoring and control", NW),
    ("Designed experiments and process optimisation", ["statistical-quality-control/08-process-improvement"]),
    ("DMAIC", ["statistical-quality-control/09-six-sigma"]),
    ("Acceptance sampling", ["statistical-quality-control/07-acceptance-sampling"]),
  ]),
  C(400, 1, "LAG-SSG 469", "Manufacturing Systems Automation", "2", "E", options=[3], topics=[
    ("Pneumatic and hydraulic components, cylinders, valves and circuits", ["mechatronics/25-hydraulic-and-pneumatic-actuators"]),
    ("Electro-pneumatic systems: solenoid valves and sequence circuits", ["mechatronics/24-solenoids-and-relays"]),
    ("Hydraulic accumulators", NW),
    ("PLC hardware configurations and ladder logic", ["mechatronics/28-supervisory-and-sequential-control"]),
    ("Logical sensors and actuators", NW),
    ("G and M codes for CNC machining", ["manufacturing-systems-automation/02-numerical-control"]),
  ]),
  C(400, 1, "LAG-SSG 461", "Digital Systems Control", "3", "E", options=[4], topics=[
    ("Key features of digital control; discrete-time signals", ["control-theory/48-digital-control-1"]),
    ("Idealised approximation, the frequency spectrum and reconstruction", ["digital-signal-processing/02-sampling-and-aliasing"]),
    ("Z-transform techniques, analysis and design methods", ["control-theory/49-digital-control-2"]),
    ("Digital control algorithms", NW),
    ("Hardware for implementation: microcontrollers and PLCs", ["hardware/04-microcontrollers"]),
    ("Optimisation and simulation", NW),
    ("Modelling physical systems", ["control-theory/03-modelling-1"]),
    ("Networked control systems", NW),
  ]),
  C(400, 1, "LAG-SSG 471", "Energy Efficiency & Conservation", "2", "E", options=[5], topics=[
    ("Energy efficiency and conservation engineering; efficient use of electricity", NW),
    ("Renewable and non-renewable energy in efficiency and conservation", NW),
    ("Efficiency, climate change and global warming; the benefits of energy management", NW),
    ("Optimising energy systems: performance metrics and sensitivity analysis", NW),
    ("Multi-objective optimisation in energy systems", ["engineering-design-and-prototyping/22-multi-objective-design-optimisation"]),
    ("The building envelope and savings opportunities", NW),
    ("Heating, ventilation and air-conditioning (HVAC); building automation", NW),
    ("Appliances, computers and power management settings", NW),
    ("Energy audits, light meters and awareness campaigns", NW),
  ]),
  # ---------------- 400 Level, second semester ----------------
  C(400, 2, "GET 499", "SIWES III: Student Industrial Work Experience Scheme III", "8", "C", units_note="24 weeks; GET 299 and GET 399 are credited this semester too",
    note="Six months in industry, a research institute or a regulatory agency, from the end of the 400 Level first semester to the start of the next session, supervised by a member of the department. At the end you hand in your log book and a full report on all three placements (GET 299, GET 399 and GET 499), then present it as a seminar to the department ([[research/24-siwes-and-internship-reports|how to write it]])."),
  # ---------------- 500 Level, first semester ----------------
  C(500, 1, "GET 501", "Engineering Project Management", "3", "C"),
  C(500, 1, "SSG 531", "Final Year Project I", "3", "C"),
  C(500, 1, "LAG-SSG 551", "Systems Reliability and Maintainability", "2", "C"),
  C(500, 1, "LAG-SSG 553", "Non-Linear Dynamics", "3", "E", options=[1]),
  C(500, 1, "LAG-SSG 569", "Computational Thermo-fluid Mechanics", "3", "E", options=[1]),
  C(500, 1, "LAG-SSG 571", "Geometric Modelling with Application Programming Interfaces", "3", "E", options=[1]),
  C(500, 1, "LAG-SSG 559", "Cloud Computing", "3", "E", options=[2]),
  C(500, 1, "LAG-SSG 561", "Advanced Robotic Systems", "3", "E", options=[2]),
  C(500, 1, "LAG-SSG 563", "Natural Language Processing", "3", "E", options=[2]),
  C(500, 1, "LAG-SSG 565", "Techniques of Planning and Scheduling", "3", "E", options=[3]),
  C(500, 1, "LAG-SSG 567", "Human Factors Engineering and Ergonomics", "3", "E", options=[3]),
  C(500, 1, "LAG-SSG 555", "Control Theory II", "2", "E", options=[4]),
  C(500, 1, "LAG-SSG 557", "Computer Aided Control Systems Design", "3", "E", options=[4]),
  C(500, 1, "LAG-SSG 573", "Image Processing", "3", "E", options=[4]),
  C(500, 1, "LAG-SSG 575", "Auditing in Energy Engineering", "3", "E", options=[5]),
  C(500, 1, "LAG-SSG 577", "Renewable Energy Systems and Technology II", "3", "E", options=[5]),
  # ---------------- 500 Level, second semester ----------------
  C(500, 2, "GET 502", "Engineering Law", "2", "C"),
  C(500, 2, "SSG 518", "Machine Learning and AI", "2", "C"),
  C(500, 2, "SSG 532", "Design Simulation, Analysis and Optimization", "2", "E"),
  C(500, 2, "SSG 560", "Final Year Project II", "3", "C",
    note="This is the second half of the project started in [[unilag-ccmas-systems-engineering/500l/ssg-531-final-year-project-i|SSG 531]]."),
  C(500, 2, "LAG-SSG 552", "Differential Geometry", "2", "E", options=[1]),
  C(500, 2, "LAG-SSG 568", "Linear and Non-Linear Thermo-Elasticity", "3", "E", options=[1]),
  C(500, 2, "LAG-SSG 554", "Ethics in AI and Robotics", "2", "E", options=[2]),
  C(500, 2, "LAG-SSG 556", "Control of Robots and Human Arms", "2", "E", options=[2]),
  C(500, 2, "LAG-SSG 566", "Systems Animation", "3", "E", options=[2, 3, 4, 5]),
  C(500, 2, "LAG-SSG 562", "Industrial Logistics", "3", "E", options=[3]),
  C(500, 2, "LAG-SSG 564", "Facilities Planning", "3", "E", options=[3]),
  C(500, 2, "LAG-SSG 558", "Machine Vision", "3", "E", options=[4]),
  C(500, 2, "LAG-EEG 526", "Synthesis and Analysis of Control Systems", "2", "E", options=[4]),
  C(500, 2, "LAG-SSG 572", "Energy Conservation and Environmental Protection", "3", "E", options=[5]),
  C(500, 2, "LAG-SSG 574", "Introductory Energy Economics", "3", "E", options=[5]),
]


def slug(c):
    return (c["code"].lower().replace(" ", "-") + "-" +
            re.sub(r"[^a-z0-9]+", "-", c["title"].lower()).strip("-"))

def page(c):
    return f"{c['level']}l/{slug(c)}"

def option_names(c):
    return "; ".join(f"Option {n}: {OPTIONS[n]}" for n in c["options"])


def main():
    for c in COURSES:
        path = ROOT / SUBJ / (page(c) + ".md")
        path.parent.mkdir(parents=True, exist_ok=True)
        old = path.read_text() if path.exists() else ""
        m = re.search(r"^id:\s*(\S+)\s*$", old, re.M)
        L = ["---"] + ([f"id: {m.group(1)}"] if m else []) + ["kind: guide", "---", "",
             f"# {c['code']}: {c['title']}", ""]
        if c.get("topics"):
            L += [f"**This page is the contents of {c['code']}: every topic in the course content, the lessons that teach it, and every part of each lesson you read.**", ""]
        elif c.get("note"):
            L += [f"**{c['code']} has no list of topics to study. Its details are below.**", ""]
        else:
            L += [f"**{c['code']} is a {c['level']} Level course in the CCMAS Systems Engineering programme. Its details are below.**", ""]
        L += [f"- **Level:** {c['level']} Level, {SEM[c['sem']]}",
              f"- **Units:** {c['units']}" + (f" ({c['units_note']})" if c.get("units_note") else ""),
              f"- **Status:** {c['status']}"]
        if c.get("options"):
            L.append(f"- **Option:** {option_names(c)}")
        if c.get("prereq"):
            L.append(f"- **Prerequisite:** {c['prereq']}")
        L.append("")
        if c.get("topics"):
            L += ["## Topics", "", og.INTRO, ""] + contents(c) + [""]
        if c.get("note"):
            for p in re.findall(r"\[\[([^|\]]+)", c["note"]):
                if not og.exists(p) and not p.startswith(SUBJ):
                    og.missing.append(p)
            L += ["## How the course runs" if c.get("topics") else "## What the course is", "", c["note"], ""]
        about = ("The details come from the University of Lagos Department of Systems Engineering student handbook "
                 "for the B.Eng. Systems Engineering programme (2024–2026), which follows the CCMAS curriculum.")
        if c.get("topics"):
            about += (" Where one line of the course content named several topics, they are split or grouped so each line stands alone,"
                      " and the topics are listed in the order you learn them. A topic marked *not written yet* has no lesson in the vault yet.")
        if c.get("unlisted"):
            about += " This course has a course content in the handbook but is missing from its tables of courses by level."
        L += ["## About this page", "", about, "", f"Back to [[{SUBJ}/index|all courses]].", ""]
        path.write_text(re.sub(r"\n{3,}", "\n\n", "\n".join(L)))

    # the index: one `## <Level> · <Semester>` heading per group (EruditeMe uses the last
    # heading above a link as its section); every course appears once, as a full-path link
    def item(c):
        extra = ""
        if c.get("options") and len(c["options"]) > 1:
            extra = " (options " + ", ".join(str(n) for n in c["options"]) + ")"
        return f"- [[{SUBJ}/{page(c)}|{c['code']} {c['title']}]]{extra}"

    I = ["---", "kind: guide", "---", "", "# UNILAG CCMAS Systems Engineering", "",
         "## What this course guide is", "",
         "**This is a guide to the B.Eng. Systems Engineering curriculum at the University of Lagos under CCMAS, the national Core Curriculum and Minimum Academic Standards: every course, and every topic in its course content, linked to the lesson in this vault that teaches it.**",
         "",
         "Pick your course below. Its page lists the topics from the course content, one per line, and each topic opens the lesson that teaches it. Topics marked *not written yet* have no lesson here yet.",
         "",
         "From 400 Level you take one of five options. Courses for every student come first in each semester, then each option's electives.",
         "",
         "Students admitted under the older curriculum have a different course list: see [[old-unilag-systems-engineering/index|Old UNILAG Systems Engineering]].",
         ""]
    for lv in sorted({c["level"] for c in COURSES}):
        for s_ in (1, 2):
            group = [c for c in COURSES if c["level"] == lv and c["sem"] == s_]
            if not group:
                continue
            common = [c for c in group if not c.get("options")]
            if common:
                I += [f"## {lv}L · {SEM[s_].capitalize()}", ""] + [item(c) for c in common] + [""]
            shared = [c for c in group if c.get("options") and len(c["options"]) > 1]
            if shared:
                I += [f"## {lv}L · {SEM[s_].capitalize()} · Electives in several options", ""] + [item(c) for c in shared] + [""]
            for n, name in OPTIONS.items():
                only = [c for c in group if c.get("options") == [n]]
                if only:
                    I += [f"## {lv}L · {SEM[s_].capitalize()} · Option {n}: {name}", ""] + [item(c) for c in only] + [""]
    mapped = sorted({c["level"] for c in COURSES if c.get("topics")})
    I += ["## About this guide", "",
          "The course list, units, status and course contents come from the department's student handbook for the B.Eng. Systems Engineering programme (2024–2026): section 5.1, the courses by level, and section 5.2, the course contents. Lecturers and staff are left out on purpose. "
          + "Levels with topics linked so far: " + (", ".join(f"{lv}" for lv in mapped) or "none") + ".", ""]
    (ROOT / SUBJ / "index.md").write_text("\n".join(I))

    topics = sum(len(c.get("topics", [])) for c in COURSES)
    nw = sum(1 for c in COURSES for t in c.get("topics", []) if t[1] is None)
    print(f"{len(COURSES)} pages, {topics} topics, {topics - nw} linked, {nw} not written yet")
    mine = sorted({m for m in og.missing})
    if mine:
        print("MISSING:", *mine, sep="\n  "); sys.exit(1)


if __name__ == "__main__":
    main()
