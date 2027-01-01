// Run via File > Scripts > Run Script File, after extracting the complete release.
// Imports only. Does not close, save, replace or render a project.
(function () {
    var root = File($.fileName).parent;
    var csv = File(root.fsName + "/edit.csv");
    if (!csv.open("r")) throw Error("Missing edit.csv");
    var lines = csv.read().replace(/\r/g, "").split("\n");
    csv.close();
    var rows = [], end = [0,0,0,0], i;
    // edit.csv uses plain ASCII identifiers, with no escaping or quoted fields.
    for (i = 1; i < lines.length; i++) {
        if (!lines[i]) continue;
        var row = lines[i].split(",");
        var track = Number(row[0]), a = Number(row[1]), b = Number(row[2]);
        if (row.length !== 5 || (track !== 2 && track !== 3) ||
            !(a >= end[track] && b > a && b <= 12570) ||
            (track === 2 && a !== end[2]) ||
            !/^media\/[a-zA-Z0-9_]+\.mp4$/.test(row[4])) throw Error("Invalid edit row " + i);
        end[track] = b;
        var file = File(root.fsName + "/" + row[4]);
        if (!file.exists) throw Error("Missing: " + row[4]);
        rows.push({ch:track, a:a, b:b, name:row[3], file:file});
    }
    if (rows.length !== 19 || end[2] !== 12570) throw Error("Incomplete edit");
    if (!app.project) throw Error("Create a new project first");
    if (!confirm("Add 19 silent clips and one 960 x 540 composition to the open project?")) return;
    app.beginUndoGroup("Import Tojita Sekai");
    try {
        var bin = app.project.items.addFolder("Tojita Sekai | silent edit");
        var comp = app.project.items.addComp("Tojita Sekai",960,540,1,419,30);
        comp.parentFolder = bin;
        for (i=0; i<rows.length; i++) {
            var r=rows[i];
            var clip=app.project.importFile(new ImportOptions(r.file));
            clip.parentFolder=bin;
            var layer=comp.layers.add(clip);
            layer.name=(r.ch===3 ? "FIX | " : "BASE | ")+r.name;
            layer.startTime=r.a/30;
            layer.inPoint=r.a/30;
            layer.outPoint=r.b/30;
            layer.label=r.ch===3 ? 2 : 8;
        }
        comp.openInViewer();
    } finally {
        app.endUndoGroup();
    }
})();
