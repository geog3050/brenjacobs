###################################################################### 
# Edit the following function definition, replacing the words
# 'name' with your name and 'hawkid' with your hawkid.
# 
# Note: Your hawkid is the login name you use to access ICON, and not
# your firsname-lastname@uiowa.edu email address.
# 
# def hawkid():
#     return(["Caglar Koylu", "ckoylu"])
###################################################################### 
def hawkid():
    return(["Brennan Jacobs", "brenjacobs"])

###################################################################### 
# Problem 1 (10 Points)
#
# This function reads all the feature classes in a workspace (folder or geodatabase) and
# prints the name of each feature class and the geometry type of that feature class in the following format:
# 'states is a point feature class'

###################################################################### 
import arcpy
import os
def printFeatureClassNames(workspace):
    try:
        arcpy.env.workspace = workspace

        featureClasses = arcpy.ListFeatureClasses()

        for fc in featureClasses:
            desc = arcpy.Describe(fc)
            print(f"{fc} is a {desc.shapeType.lower()} feature class")

    except arcpy.ExecuteError:
        print(arcpy.GetMessages(2))
    except Exception as e:
        print("Error in printFeatureClassNames: " + str(e))
###################################################################### 
# Problem 2 (20 Points)
#
# This function reads all the attribute names in a feature class or shape file and
# prints the name of each attribute name and its type (e.g., integer, float, double)
# only if it is a numerical type

###################################################################### 
def printNumericalFieldNames(inputFc, workspace):
    try:
        arcpy.env.workspace = workspace

        fields = arcpy.ListFields(inputFc)

        numericTypes = ["SmallInteger", "Integer", "BigInteger", "Single", "Double"]

        for field in fields:
            if field.type in numericTypes:
                print(field.name + " is a " + field.type + " field")

    except arcpy.ExecuteError:
        print(arcpy.GetMessages(2))
    except Exception as e:
        print("Error in printNumericalFieldNames: " + str(e))
###################################################################### 
# Problem 3 (30 Points)
#
# Given a geodatabase with feature classes, and shape type (point, line or polygon) and an output geodatabase:
# this function creates a new geodatabase and copying only the feature classes with the given shape type into the new geodatabase

###################################################################### 
import os
def exportFeatureClassesByShapeType(input_geodatabase, shapeType, output_geodatabase):
    try:
        shapeType = shapeType.lower()
        if shapeType == "line":
            shapeType = "Polyline"

        # Stop if the output geodatabase already exists, so nothing gets overwritten
        if arcpy.Exists(output_geodatabase):
            print("The output geodatabase already exists: " + output_geodatabase)
            return

        outFolder, outName = os.path.split(output_geodatabase)

        # Create the new, empty geodatabase
        arcpy.management.CreateFileGDB(outFolder, outName)

        arcpy.env.workspace = input_geodatabase

        featureClasses = arcpy.ListFeatureClasses(feature_type=shapeType)

        # Copy each matching feature class into the new geodatabase
        for fc in featureClasses:
            arcpy.management.CopyFeatures(fc, os.path.join(output_geodatabase, fc))
            print("Copied " + fc)

    except arcpy.ExecuteError:
        print(arcpy.GetMessages(2))
    except Exception as e:
        print("Error in exportFeatureClassesByShapeType: " + str(e))
###################################################################### 
# Problem 4 (40 Points)
#
# Given an input feature class or a shape file and a table in a geodatabase or a folder workspace,
# join the table to the feature class using one-to-one and export to a new feature class.
# Print the results of the joined output to show how many records matched and unmatched in the join operation. 

###################################################################### 
import os

def exportAttributeJoin(inputFc, idFieldInputFc, inputTable, idFieldTable, workspace):
    try:
        arcpy.env.workspace = workspace

        # Stop if the feature class or the table can't be found
        if not arcpy.Exists(inputFc):
            print("Could not find the feature class: " + inputFc)
            return
        if not arcpy.Exists(inputTable):
            print("Could not find the table: " + inputTable)
            return

        outputName = arcpy.Describe(inputFc).baseName + "_joined"
        outputPath = os.path.join(workspace, outputName)

        if arcpy.Exists(outputPath):
            print("The output already exists: " + outputPath)
            return

        # Remove an old temporary layer left over from a previous run
        if arcpy.Exists("tempLayer"):
            arcpy.management.Delete("tempLayer")

        # A join works on a layer, so make a temporary layer from the feature class
        arcpy.management.MakeFeatureLayer(inputFc, "tempLayer")

        arcpy.management.AddJoin("tempLayer", idFieldInputFc, inputTable, idFieldTable,
                                 "KEEP_ALL", join_operation="JOIN_ONE_TO_FIRST")

        tableName = arcpy.Describe(inputTable).baseName
        joinedField = tableName + "." + idFieldTable

        # Count how many features matched and how many did not
        matched = 0
        unmatched = 0
        with arcpy.da.SearchCursor("tempLayer", [joinedField]) as rows:
            for row in rows:
                if row[0] is None:
                    unmatched = unmatched + 1
                else:
                    matched = matched + 1

        # Save the joined layer as a new feature class
        arcpy.management.CopyFeatures("tempLayer", outputPath)

        print("Records matched: " + str(matched))
        print("Records not matched: " + str(unmatched))

    except arcpy.ExecuteError:
        # An ArcPy tool failed, so print its error messages
        print(arcpy.GetMessages(2))
    except Exception as e:
        # Any other problem, such as a wrong field name
        print("Error in exportAttributeJoin: " + str(e))

######################################################################
# MAKE NO CHANGES BEYOND THIS POINT.
######################################################################
if __name__ == '__main__' and hawkid()[1] == "hawkid":
    print('### Error: YOU MUST provide your hawkid in the hawkid() function.')
