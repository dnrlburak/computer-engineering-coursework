#include <assert.h>
#include <stdio.h>
#include <stdlib.h>

#include "merge.h"

int main(void) {
    struct nodeFB *fb = NULL;
    struct nodeGS *gs = NULL;
    struct newNodeFB *merged = NULL;

    /* insertFB maintains ascending order by id */
    insertFB(&fb, 30, 24);
    insertFB(&fb, 10, 21);
    insertFB(&fb, 20, 27);
    assert(fb->id == 10 && fb->age == 21);
    assert(fb->next->id == 20 && fb->next->age == 27);
    assert(fb->next->next->id == 30 && fb->next->next->age == 24);
    assert(fb->next->next->next == NULL);

    /* insertGS maintains descending order by id */
    insertGS(&gs, 100);
    insertGS(&gs, 300);
    insertGS(&gs, 200);
    assert(gs->id == 300);
    assert(gs->next->id == 200);
    assert(gs->next->next->id == 100);
    assert(gs->next->next->next == NULL);

    /* createFinalList interleaves FB (ascending) and GS (descending, age == -1) */
    createFinalList(&merged, fb, gs);
    int expected_ids[] = {10, 300, 20, 200, 30, 100};
    int expected_ages[] = {21, -1, 27, -1, 24, -1};

    struct newNodeFB *cur = merged;
    for (int i = 0; i < 6; i++) {
        assert(cur != NULL);
        assert(cur->id == expected_ids[i]);
        assert(cur->age == expected_ages[i]);
        cur = cur->next;
    }
    assert(cur == NULL);

    /* Free allocated nodes */
    while (fb != NULL) { struct nodeFB *tmp = fb; fb = fb->next; free(tmp); }
    while (gs != NULL) { struct nodeGS *tmp = gs; gs = gs->next; free(tmp); }
    while (merged != NULL) { struct newNodeFB *tmp = merged; merged = merged->next; free(tmp); }

    printf("All alternating linked-list merge tests PASSED.\n");
    return 0;
}
