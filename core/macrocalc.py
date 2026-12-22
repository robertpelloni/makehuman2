"""
    License information: data/licenses/makehuman_license.txt
    Author: black-punkduck

    GUI-free macro-target math (extracted from core/target.py Modelling).

    This module imports no GUI packages, so headless and API paths
    (e.g. core/baseobj.py applyAllTargets) can recalculate macros without
    importing Qt slider classes. core/target.py Modelling methods delegate
    to these functions; behaviour is unchanged.
"""


class MacroTree:
    def __init__(self):
        self.names = [ None, None, None ]
        self.values = [ 0.0, 0.0, 0.0 ]

    def insert(self, name, value):
        for i in range(0, 3):
            if self.names[i] is None:
                self.names[i] = name
                self.values[i] = value
                return

    def __str__(self):
        return (str(self.names) + " " + str(self.values))


def generateAllMacroWeights(targetlist, macroname, factor, weights):
    """
    recursive function to generate weights.  Since for example 4 different components will change the character,
    one need to figure out how much each component will be used. Therefore one need to consider the components like a tree
    for the leaf the value itself is added, otherwise we do an recursion
    """
    if len(weights) > 0:
        for i in range(0,3):
            if  weights[0].names[i] is not None:
                generateAllMacroWeights(targetlist, macroname + "-" +  weights[0].names[i], factor * weights[0].values[i], weights[1:])
    else:
        if factor > 0.01:
            targetlist.append ({"name": macroname[1:], "factor": factor})


def macroCalculation(glob, obj, m_influence):
    macros = glob.targetMacros
    macrodef = macros["macrodef"]
    components = macros["components"]
    targetlist = []
    for l in m_influence:
        #print ("   " + macrodef[l]["name"])
        comps = macrodef[l]["comp"]
        weightarray = []
        for elem in comps:
            if elem in components:
                pattern = components[elem]["pattern"]
                values  = components[elem]["values"]
                # print ("\t\tPattern:" +  str(pattern) + " " + str(values))

                if "steps" not in components[elem]:

                    # extra for sum of sliders (human phenotype)
                    #
                    sum = components[elem]["sum"]
                    m = MacroTree()
                    for i,v in enumerate(values):
                        p = pattern +  sum[i]
                        if p not in glob.targetRepo:
                            continue
                        current = glob.targetRepo[p]
                        b = current.barycentric[i]["value"]
                        if b > 0.001:
                            # print ("\t\tCurrent value " + v + " " + str(b))
                            m.insert(v, b)
                    weightarray.append(m)
                else:
                    steps = components[elem]["steps"]
                    if pattern not in glob.targetRepo:
                        continue
                    current = glob.targetRepo[pattern].value / 100
                    # print ("\t\tCurrent " + str(current) + " Divisions: " + str(len(steps)))

                    for i in range(0,len(steps)-1):
                        if current > steps[i+1]:
                            continue
                        else:
                            c = (current - steps[i]) / (steps[i+1] - steps[i])
                            m = MacroTree()
                            if c < 0.999:
                                m.insert(values[i], 1-c)
                            if c > 0.001:
                                m.insert(values[i+1], c)
                            weightarray.append(m)
                            break

        generateAllMacroWeights(targetlist, "", 1.0, weightarray)

    # The last step is the optimization: Some weightfiles are not existing.
    # So they would be a factor of 0. Sometimes targets are identical.
    # All targets are in memory and there are no duplicates. The calculated
    # target name will be mapped to the targets (using the value "t")
    # So it either add them the new targetname to a list or add the second factor if allready exists.

    sortedtargets = {}
    l = macros["targetlink"]

    for elem in targetlist:
        name = elem["name"]
        if name is not None:
            if name in l and l[name] is not None:
                if l[name] in sortedtargets:
                    sortedtargets[l[name]] += elem["factor"]
                    #print(" Add: " + name)
                else:
                    sortedtargets[l[name]] = elem["factor"]
                    #print(" New: " + name)
            else:
                pass

    # add them to screen first
    #
    for elem in sortedtargets:
        if elem in glob.macroRepo:
            # print ("  + " + str(round(sortedtargets[elem],2)) + " " + elem)
            obj.baseMesh.addTargetToMacroBuffer(sortedtargets[elem], glob.macroRepo[elem])
    obj.baseMesh.addMacroBuffer()


def macroCalculationLoad(glob, obj):
    m = glob.targetMacros['macrodef']
    #
    # create all macros
    #
    m_influence = list(range(0,len(m)))
    obj.baseMesh.prepareMacroBuffer()
    macroCalculation(glob, obj, m_influence)


def applyAllMacros(glob):
    """
    recalculate every macro target (used by baseClass.applyAllTargets).

    Runs the same macro math as Modelling.macroCalculationLoad without
    constructing a Modelling/ScaleComboItem UI object, so headless and API
    paths stay free of GUI imports.
    """
    macroCalculationLoad(glob, glob.baseClass)
