$ErrorActionPreference='Stop'
$root=Split-Path (Split-Path $PSScriptRoot)
$folder=Join-Path $root 'views-district'
function Build-Board([string]$title,[string]$subtitle,[array]$shots,[string]$file){
  $tmp=Join-Path $root 'checks\district-final\sheet'
  New-Item -ItemType Directory -Force -Path $tmp | Out-Null
  $tiles=@()
  foreach($shot in $shots){
    $inputImage=Join-Path $folder $shot[0]
    if(-not(Test-Path -LiteralPath $inputImage)){throw "Missing render: $inputImage"}
    $tile=Join-Path $tmp ('tile-'+$shot[0].Substring(0,3).Trim()+'.jpg')
    & magick -size 800x638 canvas:'#111828' $inputImage -resize '800x600!' -gravity northwest -geometry +0+0 -composite -font Arial -fill '#e1e9f3' -pointsize 21 -annotate +16+607 $shot[1] -quality 94 $tile
    if($LASTEXITCODE){throw 'Image tile creation failed'}
    $tiles+=$tile
  }
  $tmpboard=Join-Path $tmp 'board.jpg'
  & magick montage @tiles -tile 2x -geometry '800x638+8+8' -background '#182234' $tmpboard
  if($LASTEXITCODE){throw 'Image montage failed'}
  $header=Join-Path $tmp 'header.jpg'
  & magick -size 1632x112 canvas:'#182234' -font Arial -fill '#edf2f8' -pointsize 38 -annotate +21+48 $title -fill '#9aafc9' -pointsize 21 -annotate +22+83 $subtitle $header
  if($LASTEXITCODE){throw 'Image header failed'}
  & magick $header $tmpboard -append -quality 93 (Join-Path $folder $file)
  if($LASTEXITCODE){throw 'Board save failed'}
}
Build-Board 'LAYER 09 / FROM BEDROOM TO STREET' 'Connected first-person sequence / late-night residential block' @(
  @('01 Lain bedroom.png','01 / The original Painted Bedroom'),@('D01 Bedroom threshold.png','02 / From the bedroom into the upper hall'),
  @('D03 Stairwell.png','03 / Two-flight switchback'),@('D04 Ground lobby.png','04 / Mailboxes and shared service lobby'),
  @('D05 Building entry.png','05 / Step out to the street'),@('D06 Night walk.png','06 / Neighborhood and the overhead lines')) 'District walkthrough.jpg'
Build-Board 'LAYER 09 / LIFE IN THE BLOCK' 'Built rooms, facades, sidewalks and branching streets / real scene geometry' @(
  @('D09 Kitchen detail.png','01 / Private kitchen'),@('D10 Shared service room.png','02 / Shared laundry and service'),
  @('D07 Across the junction.png','03 / Junction and crosswalk'),@('D08 East lane.png','04 / The side street'),
  @('D11 Bookseller detail.png','05 / Bookseller frontage'),@('D12 Looking back at the apartment.png','06 / Apartment facade from street level')) 'District details.jpg'
