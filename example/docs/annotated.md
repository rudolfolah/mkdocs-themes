# Display names

Normalize a user-provided name before showing it in a list or heading.

<section class="docco-row" markdown="1">
<div class="docco-prose" markdown="1">

## Normalize the name

Trim spaces at the edges without changing the spelling or the spacing between words.

</div>
<div class="docco-code" markdown="1">

~~~python
def display_name(name: str) -> str:
    name = name.strip()
~~~

</div>
</section>

<section class="docco-row" markdown="1">
<div class="docco-prose" markdown="1">

## Choose a fallback

An empty or whitespace-only name becomes `Untitled`. Preserve every other name as written.

</div>
<div class="docco-code" markdown="1">

~~~python
    return name or "Untitled"
~~~

</div>
</section>
