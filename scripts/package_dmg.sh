#!/bin/zsh

set -euo pipefail

root_dir="${0:A:h:h}"
derived_data="$root_dir/build/DerivedData"
output_dir="$root_dir/dist"
stage_dir="$(mktemp -d /tmp/pathcopy-dmg.XXXXXX)"

cleanup() {
    rm -rf "$stage_dir"
}
trap cleanup EXIT

mkdir -p "$output_dir"

xcodebuild \
    -project "$root_dir/PathCopy.xcodeproj" \
    -scheme "灵动点击复制路径" \
    -configuration Release \
    -derivedDataPath "$derived_data" \
    build \
    CODE_SIGN_IDENTITY="${CODE_SIGN_IDENTITY:--}"

app_path="$(find "$derived_data/Build/Products/Release" -maxdepth 1 -type d -name '*.app' -print -quit)"
if [[ -z "$app_path" ]]; then
    print -u2 "Release app was not produced."
    exit 1
fi

cp -R "$app_path" "$stage_dir/"
ln -s /Applications "$stage_dir/Applications"

hdiutil create \
    -volname "PathCopy" \
    -srcfolder "$stage_dir" \
    -ov \
    -format UDZO \
    "$output_dir/PathCopy.dmg"

print "Created $output_dir/PathCopy.dmg"
