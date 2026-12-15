param(
    [Parameter(Mandatory=$true)][string]$Before,
    [Parameter(Mandatory=$true)][string]$After
)
# 只读比较数值筛查；同名部件可以有多个多边形配对，数字不是可见故障个数。
$checks = [ordered]@{
    'Die-cast body / access panel' = @('^Die-cast body','^Access door')
    'Bridge clamps / vertical extrusion' = @('^Bridge ledge clamp','^Bridge upright')
    'Desk tray bottom / rail' = @('^Cable tray  */  *bottom','^Cable tray  */  *rail')
    'Backbone shelf folds / extrusion lip' = @('^Folded  */  *front edge','^Extrusion  */  *lip')
    'Window sash rail / stile' = @('^Sash rail','^Sash stile')
    'Window track / track lip' = @('^Track(\.\d+)?$','^Track  /  lip')
    'Wardrobe end / stile' = @('^Folding wardrobe  */  *rail','^Folding wardrobe  */  *stile')
    'Door casing lintel / stile' = @('^Casing  */  *lintel','^Casing  */  *ash')
    'Carton base / ends' = @('^Kraft  */  *base','^Kraft  */  *(front|end)')
    'Carton / satchel groups' = @('^Hardware carton','^School  */  *satchel')
}
function GetRows($obj) {
    return @($obj.candidates.same_axial) + @($obj.candidates.same_oblique) | Where-Object { $_ }
}
function CountPair($rows,$pair,[string]$a,[string]$b) {
    return @($rows | Where-Object {
        (($_.$a -match $pair[0]) -and ($_.$b -match $pair[1])) -or
        (($_.$a -match $pair[1]) -and ($_.$b -match $pair[0]))
    }).Count
}
$bDoc=Get-Content -LiteralPath $Before -Raw | ConvertFrom-Json
$aDoc=Get-Content -LiteralPath $After -Raw | ConvertFrom-Json
if ($bDoc.input -ne $aDoc.input -or $bDoc.plane_limit_um -ne $aDoc.plane_limit_um -or $bDoc.min_projected_overlap_mm2 -ne $aDoc.min_projected_overlap_mm2) {
    throw 'Geometry mode or thresholds differ. Compare source-to-source or evaluated-to-evaluated at matched thresholds.'
}
$base = @(GetRows $bDoc)
$next = @(GetRows $aDoc)
foreach ($k in $checks.Keys) {
    $p=$checks[$k]
    $a='a'; $b='b'
    if ($k -eq 'Carton / satchel groups') { $a='group_a'; $b='group_b' }
    [PSCustomObject]@{ pair=$k; before=(CountPair $base $p $a $b); after=(CountPair $next $p $a $b) }
}
[PSCustomObject]@{ pair='All same-facing; includes other assembly contacts'; before=$base.Count; after=$next.Count }
