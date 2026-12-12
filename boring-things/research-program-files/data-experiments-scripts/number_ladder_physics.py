import scipy.constants as c, json
P=c.physical_constants
K=[
# universal
("speed of light in vacuum","u","The speed limit for light and every signal. Exact by definition of the meter."),
("Planck constant","u","Links a light particle's energy to its frequency. Exact by definition of the kilogram."),
("reduced Planck constant","u","The Planck constant divided by 2π which is the natural unit of spin."),
("Newtonian constant of gravitation","u","Sets the strength of gravity between two masses. The least precisely known basic constant."),
("elementary charge","u","The charge of one proton. Exact by definition of the ampere."),
("Boltzmann constant","u","Links temperature to the energy of moving particles. Exact by definition of the kelvin."),
("Avogadro constant","u","The number of particles in one mole. Exact by definition."),
("molar gas constant","u","The Boltzmann constant times the Avogadro constant."),
("vacuum electric permittivity","u","How strongly empty space resists an electric field."),
("vacuum mag. permeability","u","How strongly empty space carries a magnetic field. Very close to 4π × 10^−7."),
("characteristic impedance of vacuum","u","The resistance empty space offers a passing light wave. Very close to 120π ohms."),
("Stefan-Boltzmann constant","u","Sets how much light a hot object gives off per area as the fourth power of its temperature."),
("Wien wavelength displacement law constant","u","The brightest color of a hot object sits at this constant divided by its temperature. Found with the product logarithm."),
("Wien frequency displacement law constant","u","The brightest frequency of a hot object per kelvin."),
("first radiation constant","u","2πhc² which appears in the glow formula of hot objects."),
("second radiation constant","u","hc ÷ k which appears in the glow formula of hot objects."),
("Faraday constant","u","The charge carried by one mole of electrons."),
("Josephson constant","u","Frequency per volt in a superconducting junction. Used to define the volt."),
("von Klitzing constant","u","The quantum of electrical resistance h ÷ e²."),
("conductance quantum","u","The smallest step of electrical conductance 2e² ÷ h."),
("magnetic flux quantum","u","The smallest bundle of magnetic flux in a superconducting loop."),
("standard acceleration of gravity","u","The agreed pull of gravity at Earth's surface."),
("standard atmosphere","u","The agreed air pressure at sea level."),
("Planck length","u","The tiny length built from ħ and G and c where gravity and quantum effects would both matter."),
("Planck mass","u","The mass built from ħ and G and c. About the mass of a flea egg."),
("Planck time","u","The time light takes to cross one Planck length."),
("Planck temperature","u","The temperature built from ħ and G and c and k."),
("molar volume of ideal gas (273.15 K, 101.325 kPa)","u","The space one mole of an ideal gas fills at freezing point and sea level pressure."),
("Loschmidt constant (273.15 K, 101.325 kPa)","u","Particles per cubic meter of an ideal gas at freezing point and sea level pressure."),
("Sackur-Tetrode constant (1 K, 100 kPa)","u","Sets the disorder of a simple gas. Negative at these conditions."),
("atomic mass constant","u","One twelfth of the mass of a carbon-12 atom."),
("hyperfine transition frequency of Cs-133","u","The ticking rate of cesium atoms which defines the second. Exact by definition."),
("luminous efficacy","u","Lumens per watt for green light at 540 terahertz. Exact by definition of the candela."),
("electron volt","u","The energy one electron gains crossing one volt."),
("hartree energy","a","The natural unit of energy in atoms. Twice the hydrogen binding energy."),
("Rydberg constant","a","Sets the colors of light from hydrogen."),
("Rydberg constant times hc in eV","a","The energy needed to pull the electron out of hydrogen."),
("Bohr radius","a","The typical size of a hydrogen atom."),
("Bohr magneton","a","The natural unit of an electron's magnetism."),
("nuclear magneton","a","The natural unit of a proton's magnetism."),
("classical electron radius","a","The size an electron would have if all its mass came from its electric field."),
("Thomson cross section","a","How big a target a free electron is for scattering light."),
("electron Compton wavelength","a","The wavelength at which light behaves like a particle when hitting an electron."),
("quantum of circulation","a","The smallest swirl in a superfluid."),
# particles
("electron mass","p","The lightest charged particle."),
("electron mass energy equivalent in MeV","p","The electron's mass as energy."),
("proton mass","p","The positive particle in every atom's center."),
("proton mass energy equivalent in MeV","p","The proton's mass as energy."),
("neutron mass","p","The neutral particle in atomic centers."),
("neutron mass energy equivalent in MeV","p","The neutron's mass as energy."),
("muon mass","p","A heavier cousin of the electron."),
("muon mass energy equivalent in MeV","p","The muon's mass as energy."),
("tau mass energy equivalent","p","The heaviest cousin of the electron."),
("deuteron mass","p","A proton and neutron bound together."),
("alpha particle mass","p","Two protons and two neutrons bound together."),
("helion mass","p","The center of a helium-3 atom."),
("triton mass","p","The center of a tritium atom."),
("W to Z mass ratio","d","The mass of the W force carrier divided by the Z force carrier."),
("electron magn. moment","p","The electron's magnetism. Negative because its charge is negative."),
("proton magn. moment","p","The proton's magnetism."),
("neutron magn. moment","p","Negative even though the neutron has no charge because the neutron is built from charged quarks."),
("electron g factor","d","Very close to −2. The tiny difference from −2 is one of the best checked predictions in physics."),
("proton g factor","d","The proton's magnetism compared to a simple spinning charge."),
("neutron g factor","d","Negative like the neutron's magnetism."),
("muon g factor","d","Very close to −2. Its tiny difference from −2 is under close study."),
("electron gyromag. ratio","p","How fast an electron's spin wobbles in a magnetic field."),
("proton gyromag. ratio","p","How fast a proton's spin wobbles in a magnetic field. Used in medical scanners."),
("electron charge to mass quotient","p","Negative because the electron's charge is negative."),
("proton charge to mass quotient","p","Charge per mass for a proton."),
("proton rms charge radius","p","The size of the proton's charge cloud."),
("electron molar mass","p","The mass of one mole of electrons."),
# dimensionless
("fine-structure constant","d","The strength of electric attraction between charged particles. About 1/137."),
("inverse fine-structure constant","d","About 137 which famously has no known formula."),
("proton-electron mass ratio","d","A proton weighs this many electrons."),
("neutron-proton mass ratio","d","A neutron weighs a little more than a proton."),
("muon-electron mass ratio","d","A muon weighs this many electrons."),
("tau-electron mass ratio","d","A tau weighs this many electrons."),
("neutron-electron mass ratio","d","A neutron weighs this many electrons."),
("deuteron-proton mass ratio","d","A deuteron weighs just under two protons because binding energy carries mass away."),
("alpha particle-electron mass ratio","d","An alpha particle weighs this many electrons."),
("electron-muon mass ratio","d","An electron weighs this share of a muon."),
("proton-neutron magn. moment ratio","d","Close to −3/2 as the simple quark picture predicts."),
("electron-proton magn. moment ratio","d","Negative because the electron and proton spin magnets point opposite ways."),
("weak mixing angle","d","Sets how the weak force and electromagnetism mix."),
("proton mag. shielding correction","d","The tiny shielding a water molecule gives its proton."),
("electron mag. mom. anomaly","d","How far the electron's magnetism sits above the simple value. Matches theory to about 10 digits."),
("muon mag. mom. anomaly","d","How far the muon's magnetism sits above the simple value."),
("proton-muon mass ratio","d","A proton weighs this many muons."),
("electron-tau mass ratio","d","An electron weighs this share of a tau."),
("alpha particle-proton mass ratio","d","An alpha particle weighs just under four protons."),
("atomic unit of time","a","The time scale of an electron's motion in hydrogen."),
("atomic unit of velocity","a","The speed scale of an electron in hydrogen. About c times the fine-structure constant."),
("neutron Compton wavelength","p","The neutron's Compton wavelength."),
("proton Compton wavelength","p","The proton's Compton wavelength."),
("Hartree energy in eV","a","The natural unit of energy in atoms measured in electron volts."),
("Planck constant in eV/Hz","u","The Planck constant measured in electron volts per hertz."),
("Boltzmann constant in eV/K","u","The energy per kelvin measured in electron volts."),
("neutron gyromag. ratio","p","Negative like the neutron's magnetism."),
("neutron-proton mag. mom. ratio","d","Close to −2/3 as the simple quark picture predicts."),
]
import scipy.constants._codata as cd
S=set(l[:60].strip() for l in cd.txt2022.split('\n') if len(l)>60)
def fix(k):
    m={"magnetic flux quantum":"mag. flux quantum","hartree energy":"Hartree energy","electron Compton wavelength":"Compton wavelength"}
    k=m.get(k,k)
    return k.replace("magn. moment ratio","mag. mom. ratio").replace("magn. moment","mag. mom.")
out=[];miss=[]
for k,g,t in K:
    k=fix(k)
    if k not in S or k not in P: miss.append(k);continue
    v,u,unc=P[k]
    name=k[0].upper()+k[1:]
    out.append([name,v,u,g,t+(" Exact by definition." if unc==0 and "Exact" not in t else "")])
# extras not in the table
out.append(["Absolute zero in degrees Celsius",-273.15,"°C","u","The coldest possible temperature. Exact by definition of the kelvin and Celsius scales."])
out.append(["Cosmic microwave background temperature",2.7255,"K","u","The leftover glow of the early universe measured at about 2.7255 kelvin."])
print(len(out),miss)
json.dump(out,open('phys.json','w'),ensure_ascii=False)
